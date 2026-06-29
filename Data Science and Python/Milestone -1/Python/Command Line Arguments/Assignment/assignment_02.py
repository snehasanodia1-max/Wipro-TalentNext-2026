"""Assignment 2: Accept a welcome message through command line arguments and display the file name along with the welcome message."""

import sys

welcome_message = " ".join(sys.argv[1:])
file_name = sys.argv[0]

print(f"File name: {file_name}")
print(f"Welcome message: {welcome_message}")