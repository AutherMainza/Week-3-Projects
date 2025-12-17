# Student Grade Calculator

def calculate_average(grades):
    return sum(grades) / len(grades)

def assign_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "D"

def student_report(name, *grades):
    average = calculate_average(grades)
    grade = assign_grade(average)
    print(f"{name} → Average: {average:.2f}, Grade: {grade}")

student_report("Alice", 85, 90, 88)
student_report("Bob", 72, 75, 70)
student_report("Charlie", 95, 92, 93)
