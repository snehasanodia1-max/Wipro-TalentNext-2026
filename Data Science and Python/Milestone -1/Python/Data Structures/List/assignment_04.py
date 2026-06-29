# Assignment 4: Print the number of occurrences of a specified element in a list

numbers = [1, 2, 3, 2, 4, 2, 5]
element = int(input("Enter the element to count: "))

count = numbers.count(element)
print(f"The element {element} occurs {count} times in the list.")
