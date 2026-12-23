
from result import letter


def test_letter():
    assert letter(90) == "A"
    assert letter(70) == "B"
    assert letter(55) == "C"
    assert letter(40) == "F"
