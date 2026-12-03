def calculate_total(marks):
    return sum(marks)

def calculate_percentage(marks):
    return sum(marks) / len(marks)

def calculate_grade(percentage):
    if percentage >= 90 and percentage <= 100:
        return "O"
    elif percentage >= 70 and percentage <= 89:
        return "A"
    elif percentage >= 50 and percentage <= 69:
        return "B+"
    elif percentage >= 40 and percentage <= 59:
        return "B"
    elif percentage >= 20 and percentage <= 39:
        return "C"
    else:
        return "F"