PASS_MARK = 50


def letter(percentage):
    """Grade a percentage from 0 to 100."""
    if percentage >= 80:
        return "A"
    elif percentage >= 65:
        return "B"
    elif percentage >= PASS_MARK:
        return "C"
    else:
        return "F"


def passed(percentage):
    return percentage >= PASS_MARK