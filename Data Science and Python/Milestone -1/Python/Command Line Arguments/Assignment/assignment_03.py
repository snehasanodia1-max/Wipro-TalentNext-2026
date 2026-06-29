"""Assignment 3: Accept 10 numbers through command line arguments and calculate the sum of prime numbers among them."""

import sys


def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


numbers = [int(arg) for arg in sys.argv[1:11]]
prime_sum = sum(num for num in numbers if is_prime(num))

print(prime_sum)