from result import add_bonus, letter, passed


def test_letter() -> None:
    assert letter(85) == "A"
    assert letter(70) == "B"
    assert letter(55) == "C"
    assert letter(40) == "F"


def test_passed() -> None:
    assert passed(50) is True
    assert passed(49) is False


def test_add_bonus() -> None:
    assert add_bonus(80, 10) == 90
    assert add_bonus(95, 10) == 100