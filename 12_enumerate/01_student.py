students = ["Ajay", "Anmol", "Deepak", "Harry", "Pankaj"]


for i in range(len(students)):
    print(i+1, students[i])


print("--------------------------")
# enumerate(iterable, start = 0)

for i, student in enumerate(students):
    print(i + 1, student)