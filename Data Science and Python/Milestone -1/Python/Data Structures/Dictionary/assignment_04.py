# Assignment 4: Iterate over a dictionary and print keys, values, and both

dictionary = {0: 10, 1: 20, 2: 30}

print("Keys alone:")
for key in dictionary:
    print(key)

print("\nValues alone:")
for value in dictionary.values():
    print(value)

print("\nKeys and values:")
for key, value in dictionary.items():
    print(key, value)
