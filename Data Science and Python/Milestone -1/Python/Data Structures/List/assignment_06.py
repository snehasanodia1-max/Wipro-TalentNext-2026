# Assignment 6: Insert a new item before the second element in an existing list

numbers = [10, 20, 30, 40, 50]
new_item = int(input("Enter a new item to insert before the second element: "))

numbers.insert(1, new_item)
print("Updated list:", numbers)
