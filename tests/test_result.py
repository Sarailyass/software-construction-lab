from result import letter, passed, add_bonus
from result import add_bonus, letter, passed


def test_letter():
    assert letter(90) == "A"
    assert letter(70) == "B"
    assert letter(55) == "C"
    assert letter(40) == "F"


def test_boundaries():
    assert letter(80) == "A"
    assert letter(65) == "B"
    assert letter(50) == "C"


def test_passed():
    assert passed(50) is True
    assert passed(80) is True
    assert passed(49) is False

    from result import add_bonus

def test_add_bonus():
    assert add_bonus(80, 10) == 90
    assert add_bonus(95, 10) == 100
    assert add_bonus(40, 5) == 45