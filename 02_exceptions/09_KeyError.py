# Meaning: You are trying to access a dictionary key that doesn't exist.

user = {
    "name": "Ajay",
    "age": 25
}

try:
    print(user["email"])
except:
    print("Key does't exist in the dictonary")