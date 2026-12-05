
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


house = ["Noida", "Ranchi", "Noida", "Delhi"]