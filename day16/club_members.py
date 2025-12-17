# Student Club Membership

students = [
    ("Alice", 20),
    ("Bob", 21),
    ("Charlie", 19),
    ("David", 22),
    ("Eve", 20)
]

club_a = {"Alice", "Bob", "Charlie"}
club_b = {"Charlie", "David", "Eve"}

print("Club A Members:", club_a)
print("Club B Members:", club_b)

print("\nCommon Members:", club_a & club_b)
print("Only Club A:", club_a - club_b)
print("Only Club B:", club_b - club_a)
