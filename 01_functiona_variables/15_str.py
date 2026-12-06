name = "Ajay"

for char in name:
    print(char)

print("----------------------------")

result = True if 'a' in name else False   # includes

print(result)

print("----------------------------")

names = ["Ajay", "Harry", "Ron"]

result = True if 'Ajay' in name else False   # includes

print(result)

print("----------------------------")

values = [False, None, 0, 0.0, "", [], {}, (), set()]

for value in values:
    if value:
        print("Truthy")
    else:
        print("Falsy")


print("----------------------------")

name = "Ajay Prasad Verma"

print(name.startswith("Aja"))

print(name.endswith("Aja"))