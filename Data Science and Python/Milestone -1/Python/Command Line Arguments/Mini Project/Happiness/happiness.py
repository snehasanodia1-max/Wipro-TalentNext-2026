"""Mini Project: Happiness - Calculate happiness based on liked and disliked numbers."""

import sys

liked = sys.argv[1].split("-")
disliked = sys.argv[2].split("-")
given = sys.argv[3].split("-")

happiness = 0

for number in given:
    if number in liked:
        happiness += 1
    elif number in disliked:
        happiness -= 1

print(happiness)