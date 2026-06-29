# Assignment 3: Check if two non-negative values have the same last digit


def lastDigit(a, b):
    return a % 10 == b % 10


print(lastDigit(7, 17))
print(lastDigit(6, 17))
print(lastDigit(3, 113))
