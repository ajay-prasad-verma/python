
with open('names.txt', 'r') as file:
    lines = file.readlines()

for line in lines:
    print(line.rstrip())


print("-----------------------")

with open("names.txt", 'r') as file:
    for line in file:
        print(line.rstrip())

print("--------- sorted ---------")

with open("names.txt") as file:        # default is read mode
    for line in sorted(file, reverse=True):
        print(line.rstrip())