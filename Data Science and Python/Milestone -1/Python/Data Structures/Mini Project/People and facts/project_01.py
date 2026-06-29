# Project 1: People and Facts - Dictionary practice

people_facts = {
    "Jeff": "Is afraid of Dogs.",
    "David": "Plays the piano.",
    "Jason": "Can fly an airplane."
}

print("Initial list of people and facts:")
for person, fact in people_facts.items():
    print(f"{person}: {fact}")

people_facts["Jeff"] = "Is afraid of heights."
people_facts["Jill"] = "Can hula dance."

print("\nUpdated list of people and facts:")
for person, fact in people_facts.items():
    print(f"{person}: {fact}")

print("\nObservation:")
print("In Python 3.7+, dictionaries maintain insertion order.")
print("Running this program multiple times will show the same order each time.")
