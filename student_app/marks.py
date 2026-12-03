def calculate_total(marks):
    return sum(marks)


def calculate_percentage(marks):
    if len(marks) != 5:
        raise ValueError("Exactly five subject marks are required.")

    if any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Each mark must be between 0 and 100.")

    return calculate_total(marks) / 5