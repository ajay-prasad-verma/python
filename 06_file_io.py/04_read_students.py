students = []

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        students.append({"name": name, "house": house})
        print(f"{name} in {house}")


print(students)


print("---------------------")

# sort disctnory

for student in sorted(students, key= lambda student : student["name"], reverse=True):
    print(f"{student["name"]} in {student["house"]}")