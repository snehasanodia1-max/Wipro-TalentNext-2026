# Assignment 3: Return n copies of the first 2 characters, where n is the length of the string

text = input("Enter a string: ")
first_two = text[:2]
result = first_two * len(text)

print(result)
