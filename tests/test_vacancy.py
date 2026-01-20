import pytest

from src.models.vacancy import Vacancy

# =========================
# ====== Тесты Vacancy =====
# =========================


@pytest.mark.parametrize(
    "title,url,salary,desc",
    [
        ("Dev", "http://example.com", 0, ""),
        (" ML Eng ", "https://hh.ru/vacancy/1", 200000, "NLP"),
        ("Data", "https://site.com/vac/5", None, "  "),
    ],
)
def test_vacancy_init_ok(title, url, salary, desc):
    v = Vacancy(title, url, salary, desc)
    assert v.title.strip() == title.strip()
    assert v.url.startswith("http")
    assert isinstance(v.salary, int)
    assert v.salary >= 0


@pytest.mark.parametrize(
    "title,url",
    [
        ("", "https://ok"),
        ("Dev", "no-http"),
    ],
)
def test_vacancy_init_validation_errors(title, url):
    with pytest.raises(ValueError):
        Vacancy(title, url, 10, "desc")


def test_vacancy_compare(vacancy_iphone, vacancy_senior):
    assert vacancy_senior > vacancy_iphone
    assert vacancy_iphone < vacancy_senior
    assert not (vacancy_iphone == vacancy_senior)
    assert vacancy_iphone <= vacancy_senior
    assert vacancy_senior >= vacancy_iphone


@pytest.mark.parametrize(
    "raw_salary, expected",
    [
        (None, 0),
        (-1, 0),
        (100000, 100000),
    ],
)
def test_salary_normalization(raw_salary, expected):
    v = Vacancy("Dev", "https://hh.ru/v/1", raw_salary, "desc")
    assert v.salary == expected


def test_to_dict_fields(vacancy_iphone):
    data = vacancy_iphone.to_dict()
    assert set(data.keys()) == {"id", "title", "url", "salary", "description"}
    assert data["title"] == "Python Developer"
    assert data["url"].startswith("http")
