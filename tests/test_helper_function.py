from src.helper_function import filter_vacancies, get_top_vacancies, get_vacancies_by_salary, sort_vacancies


def test_filter_vacancies_by_keyword():
    vacancies = [
        {"title": "Python Developer", "description": "Backend"},
        {"title": "Java Developer", "description": "Backend"},
    ]

    result = filter_vacancies(vacancies, "python")

    assert len(result) == 1
    assert result[0]["title"] == "Python Developer"


def test_get_vacancies_by_salary_range():
    vacancies = [
        {"salary": 50000},
        {"salary": 120000},
        {"salary": 200000},
    ]

    result = get_vacancies_by_salary(vacancies, "60000-150000")

    assert len(result) == 1
    assert result[0]["salary"] == 120000


def test_sort_vacancies_by_salary_desc():
    vacancies = [
        {"salary": 50000},
        {"salary": 150000},
        {"salary": 100000},
    ]

    result = sort_vacancies(vacancies)

    assert result[0]["salary"] == 150000
    assert result[-1]["salary"] == 50000


def test_get_top_vacancies():
    vacancies = [
        {"salary": 300000},
        {"salary": 200000},
        {"salary": 100000},
    ]

    result = get_top_vacancies(vacancies, 2)

    assert len(result) == 2
    assert result[0]["salary"] == 300000
