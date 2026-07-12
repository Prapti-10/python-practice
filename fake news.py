import random

sports_subjects = [
    "Virat eKohli",
    "MS Dhoni",
    "Indian Cricket Team",
    "Football Club"
]

politics_subjects = [
    "Prime Minister",
    "Chief Minister",
    "Local Leader",
    "Parliament"
]

actions = [
    "wins a secret competition in",
    "discovers hidden treasure in",
    "builds a stadium on",
    "announces a new project in"
]

places = [
    "the Moon",
    "Antarctica",
    "the Sahara Desert",
    "the Pacific Ocean"
]

print("1. Sports")
print("2. Politics")

choice = input("Enter your choice: ")

if choice == "1":
    subject = random.choice(sports_subjects)
elif choice == "2":
    subject = random.choice(politics_subjects)
else:
    print("Invalid choice!")
    exit()

action = random.choice(actions)
place = random.choice(places)

headline = f"BREAKING NEWS: {subject} {action} {place}!"
print("\n" + headline)