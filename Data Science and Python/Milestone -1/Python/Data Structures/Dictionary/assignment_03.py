# Assignment 3: Check if a given key already exists in a dictionary

dictionary = {0: 10, 1: 20, 2: 30}
key = int(input("Enter a key to check: "))

if key in dictionary:
    print(f"Key {key} exists in the dictionary.")
else:
    print(f"Key {key} does not exist in the dictionary.")
