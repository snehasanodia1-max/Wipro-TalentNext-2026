# Assignment 5: Return n repetitions of the last n characters of the string

text = input("Enter a string: ")
n = int(input("Enter n: "))

last_n = text[-n:]
result = last_n * n

print(result)
