print("====================")

# Python Dictionary

students = {
    "Ajay":"Noida",
    "Vijay" : "Ranchi",
    "Anmol" : "Noida",
    "Anuj" : "Delhi"
}

print(students["Ajay"])

print("====================")

for student in students:  # it give key of dictionary
    print(student, students[student], sep=", ")


print("====================")


users = [
    {"name": "Ajay", "age": 25},
    {"name":"Vijay", "age": 23},
    {"name":"Anmol", "age": 20},
    {"name": "Droco", "age": None}
]

for user in users:
    print(user["name"], user["age"], sep=", ")