from __future__ import annotations

from typing import Any


class Vacancy:
    """Модель вакансии с валидацией и сравнением по зарплате."""

    __slots__ = ("_title", "_url", "_salary", "_description", "_source_id")

    def __init__(
        self, title: str, url: str, salary: int | None, description: str, source_id: str | None = None
    ) -> None:
        self._title = self._validate_title(title)
        self._url = self._validate_url(url)
        self._salary = self._normalize_salary(salary)
        self._description = self._validate_description(description)
        self._source_id = source_id

    # --- свойства (инкапсуляция) ---
    @property
    def title(self) -> str:
        return self._title

    @property
    def url(self) -> str:
        return self._url

    @property
    def salary(self) -> int:
        return self._salary

    @property
    def description(self) -> str:
        return self._description

    @property
    def source_id(self) -> str | None:
        return self._source_id

    # --- сравнение по зарплате ---
    def __lt__(self, other: "Vacancy") -> bool:
        return self.salary < other.salary

    def __le__(self, other: "Vacancy") -> bool:
        return self.salary <= other.salary

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary == other.salary

    def __gt__(self, other: "Vacancy") -> bool:
        return self.salary > other.salary

    def __ge__(self, other: "Vacancy") -> bool:
        return self.salary >= other.salary

    # --- приватная валидация ---
    def _validate_title(self, value: str) -> str:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Некорректное название вакансии")
        return value.strip()

    def _validate_url(self, value: str) -> str:
        if not isinstance(value, str) or not value.startswith("http"):
            raise ValueError("Некорректная ссылка на вакансию")
        return value

    def _normalize_salary(self, value: int | None) -> int:
        if value is None or value < 0:
            return 0
        return int(value)

    def _validate_description(self, value: str) -> str:
        return (value or "").strip()

    # сериализация для хранилища
    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self._source_id,
            "title": self._title,
            "url": self._url,
            "salary": self._salary,
            "description": self._description,
        }
