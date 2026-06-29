"""Test script for the playing_with_names module."""

from project_01 import count_the_vowels, frequency_of_letters, ispalindrome

name = input("Enter a name: ")

if ispalindrome(name):
    print("Yes it is a palindrome.")
else:
    print("No it is not a palindrome.")

print(f"No of vowels: {count_the_vowels(name)}")

frequencies = frequency_of_letters(name)
frequency_text = ", ".join(f"{letter}-{count}" for letter, count in sorted(frequencies.items()))
print(f"Frequency of letters: {frequency_text}")