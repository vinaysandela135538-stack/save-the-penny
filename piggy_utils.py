"""User-defined module for Save the Penny: constants, input checks and helpers."""

CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")
CSV_FILE = "expenses.csv"


def fmt(number):
    """Show 1800.0 as 1800 and 12.5 as 12.5."""
    return f"{round(number, 2):g}"


def read_positive_amount(prompt):
    """Keep asking until the user types a number greater than zero."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("Invalid amount. Please enter a number, e.g. 250.")
            continue
        if value != value or value in (float("inf"), float("-inf")):
            print("Invalid amount. Please enter a real number.")
        elif value <= 0:
            print("Amount must be greater than zero.")
        else:
            return value


def read_category(prompt):
    """Keep asking until the user types one of the valid categories."""
    while True:
        text = input(prompt).strip().title()
        if text in CATEGORIES:
            return text
        print("Wrong category. Choose from: " + ", ".join(CATEGORIES))


def mood_for(percent_used):
    """Return (mood, message) for the percentage of budget used."""
    if percent_used < 50:
        return "Happy", "Great going!"
    if percent_used < 80:
        return "Okay", "Keep an eye on it."
    if percent_used <= 100:
        return "Worried", "Slow down!"
    return "Broke", "Piggy is empty!"


def piggy_face(mood):
    faces = {
        "Happy": "(^ o ^)  Oink!",
        "Okay": "(o _ o)  Hmm...",
        "Worried": "(O _ O)  Uh oh!",
        "Broke": "(x _ x)  ...",
    }
    return faces[mood]
