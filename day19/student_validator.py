# Student Input Validator

def get_student_name():
    while True:
        name = input("Enter student name: ").strip()
        if name:
            return name
        print("Name cannot be empty.")

def get_student_age():
    while True:
        try:
            age = int(input("Enter student age: "))
            if age > 0:
                return age
            print("Age must be positive.")
        except ValueError:
            print("Please enter a valid number.")

students = []

for _ in range(3):
    name = get_student_name()
    age = get_student_age()
    students.append({"name": name, "age": age})

print("\nStudent Records:")
for student in students:
    print(student)
