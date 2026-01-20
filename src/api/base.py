from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class APIClient(ABC):
    """Абстрактный клиент API вакансий."""

    @abstractmethod
    def _connect(self) -> None:
        """Приватное соединение с API (инициализация сессии и базового URL)."""
        pass

    @abstractmethod
    def get_vacancies(self, keyword: str, per_page: int = 50) -> list[dict[str, Any]]:
        """Получить вакансии по ключевому слову.

        :param keyword: Поисковая фраза
        :param per_page: Сколько элементов запрашивать за один раз
        :return: Список словарей (сырые данные из API)
        """
        pass
