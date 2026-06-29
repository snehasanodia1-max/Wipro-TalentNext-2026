"""Assignment 3: Accept input from the user and append it to a txt file."""

file_name = input("Enter the file name: ")
text = input("Enter the text to append: ")

with open(file_name, "a") as file:
    file.write(text + "\n")

print("Text appended successfully.")