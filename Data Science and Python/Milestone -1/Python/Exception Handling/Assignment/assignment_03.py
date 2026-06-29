"""Assignment 3: Open a file and print its contents in title case with exception handling."""

file_name = input("Enter the file name: ")

try:
    with open(file_name, "r") as file:
        content = file.read()
except FileNotFoundError:
    print("Error: File not found.")
else:
    print(content.title())