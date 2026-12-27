students = [
    {"name": "Ajay", "house" : "Noida"},
    {"name": "Anmol", "house" : "Noida"},
    {"name": "Anuj", "house" : "Delhi"},
    {"name": "Sachin", "house" : "Delhi"},
    {"name": "Aman", "house" : "Delhi"}
]


noidas = [
    student["name"] for student in students if student["house"] == "Noida"
]


for noida in sorted(noidas):
    print(noida)


print("-------------------------")

def is_delhi(s):
    return s["house"] == "Delhi"


delhis = filter(is_delhi, students)


for delhi in sorted(delhis , key = lambda nm : nm["name"]):
    print(delhi)