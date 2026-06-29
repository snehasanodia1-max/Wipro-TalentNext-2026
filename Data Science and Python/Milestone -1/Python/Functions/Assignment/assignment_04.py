"""Question 4: Print the number of upper case and lower case letters in a string."""


def count_case_letters(text):
    upper_count = sum(1 for char in text if char.isupper())
    lower_count = sum(1 for char in text if char.islower())
    print(f"Upper case letters: {upper_count}")
    print(f"Lower case letters: {lower_count}")


text = input("Enter a string: ")
count_case_letters(text)