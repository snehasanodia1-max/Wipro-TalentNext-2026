"""Mini Project: Find the Percentage - Calculate average marks for a student."""

students = {
    "Krishna": [67, 68, 69],
    "Arjun": [70, 98, 63],
    "Malika": [52, 56, 60],
}

name = input("Enter student name: ")
marks = students[name]
average = sum(marks) / len(marks)

print(f"Average percentage mark: {int(average)}")