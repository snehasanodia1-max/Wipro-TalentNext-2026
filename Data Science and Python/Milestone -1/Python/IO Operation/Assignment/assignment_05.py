"""Assignment 5: Find the longest word from the txt file contents."""

file_name = input("Enter the file name: ")

with open(file_name, "r") as file:
    content = file.read()

words = content.split()
longest_word = max(words, key=len)

print(longest_word)