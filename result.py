PASS_MARK = 50


def letter(percentage):
    """Return the letter grade for a percentage."""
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

def add_bonus(percentage, bonus):
    """Add bonus points without exceeding 100."""
    return min(percentage + bonus, 100)

def add_bonus(percentage, bonus):
    """Add bonus points without exceeding 100."""
    return min(percentage + bonus, 100)