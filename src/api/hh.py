from __future__ import annotations

from typing import Any

import requests

from src.api.base import APIClient


class HHClient(APIClient):
    """Клиент hh.ru."""

    __slots__ = ("__base_url", "_session")

    def __init__(self) -> None:
        self.__base_url: str | None = "https://api.hh.ru/vacancies"
        self._session: requests.Session | None = None

    def _connect(self) -> None:
        # Реализацию сделаем на шаге 3
        return requests.get(self.__base_url).status_code

    def get_vacancies(self, keyword: str, per_page: int = 50) -> list[dict[str, Any]]:
        # Реализацию сделаем на шаге 3
        if self._connect() == 200:
            params = {"text": keyword, "per_page": per_page, "page": 0}
            return requests.get(self.__base_url, params=params).json()["items"]
        return "Соединение отсутствует"


qwerty = HHClient()
print(qwerty.get_vacancies("разработчик"))
