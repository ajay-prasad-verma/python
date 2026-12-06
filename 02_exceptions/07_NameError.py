
# Meaning: You are trying to use a variable that hasn't been defined.

try:

    print(username)

except NameError:
    print("Username is not defined")