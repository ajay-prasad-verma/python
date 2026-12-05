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

print("---------------------------------")

product = {
    "name":"MacOS",
    "ram":"8GB",
    "size":"13 inches",
    "model":"M5"
}

product["company"] = "Apple"

del product["size"]

name, model, *_ = product.values();

name, model, *rest = product.values();

print(name)
print(rest)
print(product)