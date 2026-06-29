# Assignment 5: Replace last value of tuples in a list to 100

tuple_list = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]

updated_list = []
for t in tuple_list:
    updated_list.append(t[:-1] + (100,))

print(updated_list)
