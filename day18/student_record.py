# Student Record Manager

def add_student(name, age, major):
    with open("records.txt", "a") as file:
        file.write(f"{name},{age},{major}\n")

def view_students():
    with open("records.txt", "r") as file:
        for line in file:
            name, age, major = line.strip().split(",")
            print(f"Name: {name}, Age: {age}, Major: {major}")

# Add students
add_student("Alice", 20, "Computer Science")
add_student("Bob", 21, "Mechanical Engineering")
add_student("Charlie", 19, "Information Systems")
add_student("David", 22, "Electrical Engineering")
add_student("Eve", 20, "Software Engineering")

print("Student Records:\n")
view_students()
