from typing import Any

import pytest

from src.api.hh import HHClient

# =============================
# ====== Тесты HHClient =======
# =============================


class _FakeResponse:
    def __init__(self, status_code: int, payload: dict[str, Any]):
        self.status_code = status_code
        self._payload = payload

    def json(self) -> dict[str, Any]:
        return self._payload


class _FakeSession:
    def __init__(self):
        self.last_url = None
        self.last_params = None

    def get(self, url: str, params: dict[str, Any] | None = None):
        self.last_url = url
        self.last_params = params
        # Возвращаем "успешный" ответ для запроса вакансий
        if url.endswith("/vacancies"):
            return _FakeResponse(
                200,
                {
                    "items": [
                        {
                            "id": "1",
                            "name": "Python Developer",
                            "alternate_url": "https://hh.ru/v/1",
                            "salary": {"from": 150000, "to": 250000},
                            "snippet": {"requirement": "Django"},
                        }
                    ]
                },
            )
        # Пинг базового URL в _connect()
        return _FakeResponse(200, {})


def test_get_vacancies_calls_connect_and_returns_items(monkeypatch):
    client = HHClient()

    def fake_connect(self):
        self._base_url = "https://api.hh.ru"
        self._session = _FakeSession()

    # подменяем приватное подключение
    monkeypatch.setattr(HHClient, "_connect", fake_connect, raising=True)

    items = client.get_vacancies("python", per_page=3)
    assert isinstance(items, list)
    assert items and items[0]["id"] == "1"


def test_request_params_formed(monkeypatch):
    client = HHClient()

    fake_session = _FakeSession()

    def fake_connect(self):
        self._base_url = "https://api.hh.ru"
        self._session = fake_session

    monkeypatch.setattr(HHClient, "_connect", fake_connect, raising=True)

    _ = client.get_vacancies("data engineer", per_page=5)
    assert fake_session.last_url.endswith("/vacancies")
    assert fake_session.last_params["text"] == "data engineer"
    assert fake_session.last_params["per_page"] == 5


def test_connect_raises_on_bad_status(monkeypatch):
    # здесь реально вызываем _connect(), поэтому временно реализуем фейковую requests.Session
    import requests

    class _BadSession:
        def get(self, url, params=None):
            class R:
                status_code = 500

                def json(self):
                    return {}

            return R()

    def fake_session(*args, **kwargs):
        return _BadSession()

    monkeypatch.setattr(requests, "Session", fake_session, raising=True)

    client = HHClient()
    with pytest.raises(RuntimeError):
        client._connect()
