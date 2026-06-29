# Assignment 2: Check whether a given String is a Palindrome or not

text = input("Enter a string: ")

if text == text[::-1]:
    print(f"{text} is a palindrome.")
else:
    print(f"{text} is not a palindrome.")
