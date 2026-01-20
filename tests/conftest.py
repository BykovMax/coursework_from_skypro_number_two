from pathlib import Path

import pytest

from src.models.vacancy import Vacancy


@pytest.fixture
def tmp_json(tmp_path: Path) -> Path:
    return tmp_path / "vacancies.json"


@pytest.fixture
def vacancy_iphone() -> Vacancy:
    return Vacancy(
        title="Python Developer",
        url="https://hh.ru/vacancy/123",
        salary=150000,
        description="Опыт с Django",
        source_id="123",
    )


@pytest.fixture
def vacancy_senior() -> Vacancy:
    return Vacancy(
        title="Senior Python Engineer",
        url="https://hh.ru/vacancy/999",
        salary=300000,
        description="Опыт с FastAPI",
        source_id="999",
    )
