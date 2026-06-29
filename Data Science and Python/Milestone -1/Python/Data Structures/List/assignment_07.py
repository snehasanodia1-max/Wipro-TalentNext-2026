# Assignment 7: Remove the item from a specified index in a list

numbers = [10, 20, 30, 40, 50]
index = int(input("Enter the index to remove: "))

removed_item = numbers.pop(index)
print(f"Removed item: {removed_item}")
print("Updated list:", numbers)
