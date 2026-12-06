
name = input("What's your name,house? ")

with open("students.csv", 'a') as file:
    file.write(f"{name}\n")