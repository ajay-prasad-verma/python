students = [
    {"name": "Ajay", "house" : "Noida"},
    {"name": "Anmol", "house" : "Faridabad"},
    {"name": "Anuj", "house" : "Delhi"},
    {"name": "Sachin", "house" : "Delhi"}
]

houses = set()

for student in students:
    houses.add(student["house"])

print(houses)

for house in houses:
    print(house)