"""Assignment 4: Check whether the number at a given index is positive or negative."""

numbers = [5, -3, 8, -1, 0, 12, -7, 4, -9, 6]

try:
    index = int(input("Enter an index: "))
    number = numbers[index]
except ValueError:
    print("Error: Please enter a valid integer index.")
except IndexError:
    print("Error: Invalid index.")
else:
    if number > 0:
        print(f"The number at index {index} is positive.")
    elif number < 0:
        print(f"The number at index {index} is negative.")
    else:
        print(f"The number at index {index} is zero.")