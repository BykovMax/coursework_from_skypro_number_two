from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .base import Storage


class JSONStorage(Storage):
    """Хранилище в JSON c дедупликацией по 'id' (если есть) иначе по 'url'."""

    __slots__ = ("_filename",)

    def __init__(self, filename: str | Path = "vacancies.json") -> None:
        self._filename = Path(filename)

    def _read_all(self) -> list[dict[str, Any]]:
        if not self._filename.exists():
            return []
        with self._filename.open("r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                return data if isinstance(data, list) else []
            except json.JSONDecodeError:
                return []

    def _write_all(self, items: list[dict[str, Any]]) -> None:
        self._filename.parent.mkdir(parents=True, exist_ok=True)
        with self._filename.open("w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False, indent=2)

    def add(self, items: list[dict[str, Any]]) -> None:
        existing = self._read_all()

        def key(x: dict[str, Any]) -> tuple:
            return (x.get("id") or "", x.get("url") or "")

        seen = {key(x) for x in existing}
        for it in items:
            k = key(it)
            if k not in seen:
                existing.append(it)
                seen.add(k)
        self._write_all(existing)

    def get(self, **filters: Any) -> list[dict[str, Any]]:
        data = self._read_all()
        # простой фильтр по подстроке в title/description и min_salary
        keyword: str | None = filters.get("keyword")
        min_salary: int | None = filters.get("min_salary")

        def match(x: dict[str, Any]) -> bool:
            ok = True
            if keyword:
                text = f"{x.get('title','')} {x.get('description','')}".lower()
                ok = ok and (keyword.lower() in text)
            if min_salary is not None:
                ok = ok and (int(x.get("salary") or 0) >= int(min_salary))
            return ok

        return [x for x in data if match(x)]

    def delete(self, **filters: Any) -> int:
        before = self._read_all()
        if not before:
            return 0
        to_keep = self.get(**{k: v for k, v in {"keyword": None, "min_salary": None}.items()})
        # удаление по keyword/min_salary
        del_filters = filters.copy()
        ids_to_delete = {(x.get("id") or "", x.get("url") or "") for x in self.get(**del_filters)}
        after = [x for x in before if (x.get("id") or "", x.get("url") or "") not in ids_to_delete]
        self._write_all(after)
        return len(before) - len(after)
