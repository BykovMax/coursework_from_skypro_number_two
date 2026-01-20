from src.api.hh import HHClient
from src.helper_function import filter_vacancies, get_top_vacancies, get_vacancies_by_salary, sort_vacancies
from src.models.vacancy import Vacancy
from src.storage.json_storage import JSONStorage


def hh_to_vacancy_dict(hh_item: dict) -> dict:
    salary = hh_item.get("salary") or {}
    salary_value = salary.get("from") or salary.get("to") or 0

    vacancy = Vacancy(
        title=hh_item.get("name", ""),
        url=hh_item.get("alternate_url", ""),
        salary=salary_value,
        description=hh_item.get("snippet", {}).get("responsibility", ""),
        source_id=str(hh_item.get("id")),
    )
    return vacancy.to_dict()


def print_vacancies(vacancies):
    if not vacancies:
        print("Вакансии не найдены")
        return

    for v in vacancies:
        print(f"\nНазвание: {v['title']}\n" f"Зарплата: {v['salary']} руб.\n" f"Ссылка: {v['url']}\n" f"{'-' * 40}")


def user_interaction():
    print("Поиск вакансий с hh.ru\n")

    keyword = input("Введите поисковый запрос: ")
    top_n = int(input("Введите количество вакансий (TOP N): "))
    filter_word = input("Введите ключевое слово для фильтрации: ")
    salary_range = input("Введите диапазон зарплат (например 50000-150000): ")

    hh_api = HHClient()
    storage = JSONStorage("data/vacancies.json")

    hh_vacancies = hh_api.get_vacancies(keyword)
    vacancies = [hh_to_vacancy_dict(v) for v in hh_vacancies]

    storage.add(vacancies)

    filtered = filter_vacancies(vacancies, filter_word)
    ranged = get_vacancies_by_salary(filtered, salary_range)
    sorted_vacs = sort_vacancies(ranged)
    top_vacs = get_top_vacancies(sorted_vacs, top_n)

    print_vacancies(top_vacs)


if __name__ == "__main__":
    user_interaction()
