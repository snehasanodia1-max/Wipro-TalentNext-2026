# Assignment 9: Reverse a given number and print it

num = int(input())
reversed_num = 0

while num > 0:
    reversed_num = reversed_num * 10 + num % 10
    num //= 10

print(reversed_num)
