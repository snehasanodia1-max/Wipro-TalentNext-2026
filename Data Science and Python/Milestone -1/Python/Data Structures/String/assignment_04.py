# Assignment 4: Remove 'x' from first and last position if present

text = input("Enter a string: ")

if len(text) > 0 and text[0] == 'x':
    text = text[1:]

if len(text) > 0 and text[-1] == 'x':
    text = text[:-1]

print(text)
