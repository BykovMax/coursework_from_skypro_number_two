from unittest.mock import patch

from src.main import hh_to_vacancy_dict, print_vacancies


def test_hh_to_vacancy_dict():
    hh_item = {
        "id": "123",
        "name": "Python Developer",
        "alternate_url": "https://hh.ru/vacancy/123",
        "salary": {"from": 100000},
        "snippet": {"responsibility": "Write code"},
    }

    result = hh_to_vacancy_dict(hh_item)

    assert result["title"] == "Python Developer"
    assert result["salary"] == 100000
    assert result["url"].startswith("http")
    assert result["id"] == "123"


def test_print_vacancies_output(capsys):
    vacancies = [
        {
            "title": "Python Developer",
            "salary": 150000,
            "url": "https://hh.ru/vacancy/1",
        }
    ]

    print_vacancies(vacancies)

    captured = capsys.readouterr()

    assert "Python Developer" in captured.out
    assert "150000" in captured.out


def test_print_vacancies_empty(capsys):
    print_vacancies([])

    captured = capsys.readouterr()

    assert "Вакансии не найдены" in captured.out
