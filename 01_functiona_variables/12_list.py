
"""
Supports multiple data types.

Dynamic size.

Mutable (you can modify elements).

Built into Python.
"""

my_list = [10, "Ajay", 25.5, True]

my_list.append(4)  # push

my_list.pop()

print(my_list)

print("====================")

students = ["Ajay", "Vijay", "Anmol", "Anuj"]

for student in students:
    print(student)


print("----- array lenth ----", len(students))

for i in range(len(students)):
    print("Rank",i, students[i])


# Destructuring

house = ["Noida", "Ranchi", "Noida", "Delhi"]


a, b, *rest = house;

print(a,b,rest)

# Spread operator

arr1 = [1,2,3]
arr2 = [*arr1, 10.11, 12]

print(arr2)



print("---------------------")

names = []

for _ in range(3):
    name = input("What's your name? ")
    names.append(name)


for name in sorted(names):
    print(name)

for name in sorted(names, reverse=True):
    print(name)