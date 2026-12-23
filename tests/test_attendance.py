from attendance import can_sit_exam

def test_75_percent_can_sit_exam():
    assert can_sit_exam(75) is True

def test_below_75_percent_cannot_sit_exam():
    assert can_sit_exam(74.9) is False
