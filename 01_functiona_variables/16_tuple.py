# Tuple is a built in data type in python, that is used to store multiple value in order way.

# Featrures
# Order, Immutable (can't change the element), Allows Duplicate, Allow Differents data types, indexed


# Multiple way to create tuples

user = ("Ajay", 25, "Noida", True)

print(user)
print(type(user))

print("------------------------")

user = "Ajay", 25, "Noida", True

print(user)
print(type(user))

print("------------------------")

numbers = tuple([12,3,4,5,6,7,8])

print(numbers)
print(type(numbers))

print("------------------------")

numbers = (10)  # this is not tuple

print(numbers)
print(type(numbers))

print("------------------------")

numbers = (10,)  # after adding , it become tuples

print(numbers)
print(type(numbers))

print("------------------------")

numbers = 10,  # after adding , it become tuples

print(numbers)
print(type(numbers))

print("------------------------")

"""
 0,  1, 2, 3
 -4,-3,-2,-1
 """

fruits = ("Apple", "Mango", "Banana", "Orange")

print(fruits[0])
print(fruits[-4])

print("------------------------")

# Slicing last index exclude

numbers = (10, 20, 30, 40, 50, 60)

print(numbers[1:4]) # (20, 30, 40)
print(numbers[:3])   # (10, 20, 30)
print(numbers[2:])   # (30, 40, 50, 60)
print(numbers[::2])  # (10, 30, 50)
print(numbers[::-1]) # (60, 50, 40, 30, 20, 10)  # revers the tuple

print("------------------------")

# Kisi value ki occurrences count karta hai.
print(numbers.count(30))  # how many time they are in tuples
print(numbers.index(30))

print("------------------------")

users = (
    ("Ajay", 25),
    ("Rahul", 26),
    ("Amit", 24)
)

print(users[0])
print(users[0][0])
print(users[1][1])

print("------------------------")

data = (10, 20, [30, 40])

data[2].append(50)

print(data)  # (10, 20, [30,40,50]) # we can't append data in tuple but in list can

print("------------------------")

a = (10, 20, 30)
b = (40, 50)

# Concatenation
print(a + b)
# (10, 20, 30, 40, 50)

# Repetition
print(a * 2)
# (10, 20, 30, 10, 20, 30)

# Membership
print(20 in a)
# True

# Length
print(len(a))
# 3

# Minimum and Maximum
print(min(a))  # 10
print(max(a))  # 30

# Sum
print(sum(a))  # 60

print("-----------")

name = "Ajay"

print(hash(name))

print("---------------------------")

# A tuble can be a key in dict

user = {
    ("Ajay", 25): "Developer",
    ("Rahul", 26): "Designer"
}

print(user[("Ajay", 25)])

print("---------------------------")

a = (10, 20, 30)
print(hash(a))  # Works

print("---------------------------")

b = (10, 20, [30, 40])
print(hash(b))  # TypeError - Because tuple ke andar ek list hai, aur list unhashable hai.