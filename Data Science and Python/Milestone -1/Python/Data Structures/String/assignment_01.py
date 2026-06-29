# Assignment 1: Count the number of upper and lower case letters in a String

text = input("Enter a string: ")

upper_count = 0
lower_count = 0

for char in text:
    if char.isupper():
        upper_count += 1
    elif char.islower():
        lower_count += 1

print(f"Upper case letters: {upper_count}")
print(f"Lower case letters: {lower_count}")
