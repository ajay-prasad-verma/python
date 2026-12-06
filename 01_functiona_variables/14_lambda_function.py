"""
A lambda function is a anonymous function defined using lambda keyword. it can take any no. of arguments but contain
only one expression.
"""

x = 4
y = 6

# def sum(a,b):
#     return a+b

sum = lambda a,b : a+b

print("sum", sum(x,y))

print("----------------------")

# map() – Every item ko transform karta hai.

numbers = [1,2,3,4, 5]

result = list(map(lambda x: x * 2, numbers))

print(result)

print("----------------------")

# filter() - filter the item according to the conditions

result = list(filter(lambda x: x % 2 == 0, numbers))

print(result)

print("----------------------")

users = [
    {"name": "Ajay", "age": 25},
    {"name": "Rahul", "age": 22},
    {"name": "Amit", "age": 28}
]

result = sorted( users, key = lambda user :  user["name"]  )

print(result)

print("----------------------")

maximum = lambda a, b: a if a > b else b
print(maximum(10, 20))