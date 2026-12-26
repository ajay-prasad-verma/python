students = [
    {"name": "Ajay", "house" : "Noida"},
    {"name": "Anmol", "house" : "Faridabad"},
    {"name": "Anuj", "house" : "Delhi"},
    {"name": "Sachin", "house" : "Delhi"},
    {"name": "Aman", "house" : "delhi"}
]

houses = set()

for student in students:
    houses.add(student["house"])

print(houses)
# print(houses[0]) # cant do we have convert in list first houses_list = list(houses)

for house in houses:
    print(house)

print("--------------------------------")

if "Noida" in houses:
    print("Found")