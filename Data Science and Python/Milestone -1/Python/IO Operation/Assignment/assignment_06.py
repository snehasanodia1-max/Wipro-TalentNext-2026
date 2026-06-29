"""Assignment 6: Count the frequency of a user entered word in a txt file."""

file_name = input("Enter the file name: ")
word = input("Enter the word to search: ")

with open(file_name, "r") as file:
    content = file.read()

words = content.split()
frequency = words.count(word)

print(frequency)