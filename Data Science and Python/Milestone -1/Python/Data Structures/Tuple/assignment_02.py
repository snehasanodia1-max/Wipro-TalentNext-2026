# Assignment 2: Check whether an element exists in a tuple or not

numbers = (10, 20, 30, 40, 50)
element = int(input("Enter an element to check: "))

if element in numbers:
    print(f"Element {element} exists in the tuple.")
else:
    print(f"Element {element} does not exist in the tuple.")
