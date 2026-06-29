"""Mini Project: Find the Secret - Determine meeting time and place from a text file."""

from collections import Counter

file_name = input("Enter the file name: ")

with open(file_name, "r") as file:
    lines = file.readlines()

line_count = len(lines)

if line_count > 12:
    hour = line_count - 12
    meeting_time = f"{hour} PM"
else:
    meeting_time = f"{line_count} AM"

words = []
for line in lines:
    for word in line.split():
        cleaned_word = word.strip(".,!?;:\"'")
        if cleaned_word:
            words.append(cleaned_word)

most_common_word = Counter(words).most_common(1)[0][0]
meeting_place = f"{most_common_word} Street"

print(f"Meeting at {meeting_place} at {meeting_time}")