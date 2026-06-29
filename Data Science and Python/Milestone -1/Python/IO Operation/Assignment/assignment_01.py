"""Assignment 1: Read the entire content from a txt file and display it."""

file_name = input("Enter the file name: ")

with open(file_name, "r") as file:
    content = file.read()

print(content)