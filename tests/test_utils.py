import pytest

from src.utils.helpers import extract_salary

# ===============================
# ====== Тесты helpers ==========
# ===============================


@pytest.mark.parametrize(
    "payload, expected",
    [
        ({}, 0),
        ({"salary": None}, 0),
        ({"salary": {"from": 100000, "to": 200000}}, 150000),
        ({"salary": {"from": 120000, "to": None}}, 120000),
        ({"salary": {"from": None, "to": 180000}}, 180000),
    ],
)
def test_extract_salary(payload, expected):
    assert extract_salary(payload) == expected
