
from result import letter, passed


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
