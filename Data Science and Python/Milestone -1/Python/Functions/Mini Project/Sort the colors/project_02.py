"""Mini Project: Sort the Colors - Sort a hyphen-separated sequence of colors alphabetically."""


def sort_colors(color_string):
    colors = color_string.split("-")
    return "-".join(sorted(colors))


sample_1 = "green-red-yellow-black-white"
sample_2 = "PINK-BLUE-TAN-PURPLE"

print(sort_colors(sample_1))
print(sort_colors(sample_2))

color_string = input("Enter a hyphen-separated sequence of colors: ")
print(sort_colors(color_string))