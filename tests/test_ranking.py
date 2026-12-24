from ranking import class_average, honour_list, top_student


def test_normal_class() -> None:
    marks = {"Ayesha": 84.0, "Bilal": 40.0}
    assert top_student(marks) == "Ayesha"
    assert class_average(marks) == 62.0
    assert honour_list("Ayesha") == ["Ayesha"]

def test_top_student_with_zero_percent() -> None:
    assert top_student({"Ayesha": 0.0}) == "Ayesha"


def test_top_student_empty_class_raises_value_error() -> None:
    import pytest
    with pytest.raises(ValueError):
        top_student({})


def test_class_average_empty_class_raises_value_error() -> None:
    import pytest
    with pytest.raises(ValueError):
        class_average({})


def test_honour_list_default_is_fresh_for_each_call() -> None:
    first = honour_list("First")
    second = honour_list("Second")
    assert first == ["First"]
    assert second == ["Second"]
