import json
from pathlib import Path

from src.storage.json_storage import JSONStorage

# ===============================
# ====== Тесты JSONStorage ======
# ===============================


def test_add_and_no_duplicates(tmp_json: Path):
    storage = JSONStorage(tmp_json)

    v1 = {"id": "1", "title": "Python Dev", "url": "https://hh.ru/v/1", "salary": 100, "description": "Django"}
    v1_dup = {"id": "1", "title": "Python Dev", "url": "https://hh.ru/v/1", "salary": 100, "description": "Django"}
    v2 = {"id": "2", "title": "Data Eng", "url": "https://hh.ru/v/2", "salary": 200, "description": "Airflow"}

    storage.add([v1, v1_dup, v2])

    with tmp_json.open("r", encoding="utf-8") as f:
        data = json.load(f)

    assert isinstance(data, list)
    # дублей быть не должно
    assert len(data) == 2
    assert {x["id"] for x in data} == {"1", "2"}


def test_get_with_filters(tmp_json: Path):
    storage = JSONStorage(tmp_json)

    storage.add(
        [
            {"id": "1", "title": "Python Dev", "url": "https://hh.ru/v/1", "salary": 120, "description": "Django"},
            {"id": "2", "title": "Data Eng", "url": "https://hh.ru/v/2", "salary": 200, "description": "ETL Airflow"},
            {"id": "3", "title": "QA", "url": "https://hh.ru/v/3", "salary": 80, "description": "pytest"},
        ]
    )

    got_keyword = storage.get(keyword="airflow")
    assert len(got_keyword) == 1
    assert got_keyword[0]["id"] == "2"

    got_min_salary = storage.get(min_salary=100)
    assert {x["id"] for x in got_min_salary} == {"1", "2"}


def test_delete_by_keyword(tmp_json: Path):
    storage = JSONStorage(tmp_json)

    storage.add(
        [
            {"id": "1", "title": "Python Dev", "url": "https://hh.ru/v/1", "salary": 120, "description": "Django"},
            {"id": "2", "title": "Data Eng", "url": "https://hh.ru/v/2", "salary": 200, "description": "ETL Airflow"},
            {"id": "3", "title": "QA", "url": "https://hh.ru/v/3", "salary": 80, "description": "pytest"},
        ]
    )

    deleted = storage.delete(keyword="django")
    assert deleted == 1

    # осталось две
    left = storage.get()
    assert len(left) == 2
    assert {x["id"] for x in left} == {"2", "3"}
