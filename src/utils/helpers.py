from __future__ import annotations

from typing import Any


def extract_salary(item: dict[str, Any]) -> int:
    """Упрощённая нормализация salary из ответа hh.ru."""
    salary = item.get("salary")
    if not salary:
        return 0
    fr = salary.get("from")
    to = salary.get("to")
    if fr and to:
        return int((fr + to) // 2)
    if fr:
        return int(fr)
    if to:
        return int(to)
    return 0
