# Student Data Organizer

students = [
    {"name": "Alice", "age": 20, "marks": 95},
    {"name": "Bob", "age": 21, "marks": 82},
    {"name": "Charlie", "age": 19, "marks": 67},
    {"name": "David", "age": 22, "marks": 74},
    {"name": "Eve", "age": 20, "marks": 89}
]

def calculate_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    else:
        return "D"

for student in students:
    student["grade"] = calculate_grade(student["marks"])
    print(f"{student['name']}: Age {student['age']}, Marks {student['marks']} – Grade: {student['grade']}")
