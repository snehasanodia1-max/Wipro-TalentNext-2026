"""Assignment 4: Read contents from a txt file line by line and store each line into a list."""

file_name = input("Enter the file name: ")

lines = []
with open(file_name, "r") as file:
    for line in file:
        lines.append(line.rstrip("\n"))

print(lines)