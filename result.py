PASS_MARK = 50


def letter(percentage):
    """Return A, B, C or F for a percentage."""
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