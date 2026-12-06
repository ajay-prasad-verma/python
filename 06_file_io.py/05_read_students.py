import csv

students = []

# with open("students.csv") as file:
#     reader = csv.reader(file)   # it reading as a list
#     for name, *home in reader:
#         students.append({"name": name, "home": ", ".join(home)})

with open("students.csv") as file:
    reader = csv.DictReader(file)   # it reading as a dictonary
    for row in reader:
        students.append(row)


print(students)


print("---------------------")

# sort disctnory

for student in sorted(students, key= lambda student : student["name"], reverse=True):
    print(f"{student["name"]} in {student["home"]}")