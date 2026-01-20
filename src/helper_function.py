from typing import Any, List, Dict


def filter_vacancies(vacancies_list: List[Dict[str, Any]], filter_words: List[str]) -> List[Dict[str, Any]]:
    return [
        x for x in vacancies_list if any(word.lower() in (x.get("description") or "").lower() for word in filter_words)
    ]


def get_vacancies_by_salary(filtered_vacancies: List[Dict[str, Any]], salary_range: str) -> List[Dict[str, Any]]:
    salary_list = [int(s.strip()) for s in salary_range.split("-")]
    min_salary, max_salary = salary_list[0], salary_list[1]
    return [
        x
        for x in filtered_vacancies
        if isinstance(x.get("salary"), int) and min_salary <= x.get("salary") <= max_salary
    ]


def sort_vacancies(ranged_vacancies: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return sorted(ranged_vacancies, key=lambda x: x.get("salary", 0), reverse=True)


def get_top_vacancies(sorted_vacancies: List[Dict[str, Any]], top_n: int) -> List[Dict[str, Any]]:
    return sorted_vacancies[:top_n]
