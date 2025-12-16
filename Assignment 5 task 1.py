student_marks = {
    'Alice': 85,
    'Bob': 90,
    'Charlie': 78,
    'David': 92,
    'Eve': 88
}
name_to_find = input("Enter the student's name: ")

marks = student_marks.get(name_to_find, "Student not found.")

if isinstance(marks, int):
    print(f"{name_to_find}'s marks: {marks}")
else:
    print(marks)

