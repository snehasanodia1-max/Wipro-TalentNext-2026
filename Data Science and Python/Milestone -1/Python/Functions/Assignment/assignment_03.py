"""Question 3: Calculate and return the factorial of a non-negative integer."""


def factorial(n):
    if n < 0:
        raise ValueError("Factorial is defined only for non-negative integers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


num = int(input("Enter a non-negative integer: "))
print(factorial(num))