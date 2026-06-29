"""Assignment 2: Read the first n lines from a txt file."""

file_name = input("Enter the file name: ")
n = int(input("Enter the number of lines to read: "))

with open(file_name, "r") as file:
    for _ in range(n):
        line = file.readline()
        if not line:
            break
        print(line, end="")