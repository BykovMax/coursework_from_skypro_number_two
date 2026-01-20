from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class Storage(ABC):
    """Абстракция для хранилища вакансий."""

    @abstractmethod
    def add(self, items: list[dict[str, Any]]) -> None:
        """Добавить список вакансий в хранилище (без дублей)."""
        raise NotImplementedError

    @abstractmethod
    def get(self, **filters: Any) -> list[dict[str, Any]]:
        """Получить вакансии по критериям (например, keyword='python')."""
        raise NotImplementedError

    @abstractmethod
    def delete(self, **filters: Any) -> int:
        """Удалить вакансии по критериям. Вернуть число удалённых."""
        raise NotImplementedError
