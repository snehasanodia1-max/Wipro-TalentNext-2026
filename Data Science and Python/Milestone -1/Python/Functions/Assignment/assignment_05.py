"""Question 5: Print the even numbers from a given list."""


def print_even_numbers(numbers):
    even_numbers = [num for num in numbers if num % 2 == 0]
    print(even_numbers)


sample_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print_even_numbers(sample_list)