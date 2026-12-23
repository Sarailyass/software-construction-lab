
def letter(percentage):
    """Return the letter grade for a percentage."""
    if percentage >= 80:
        return "A"
    elif percentage >= 65:
        return "B"
    elif percentage >= 50:
        return "C"
    else:
        return "F"
