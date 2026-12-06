# Meaning: You are accessing a list index that doesn't exist.

numbers = [10, 20, 30]

try:
    print(numbers[5])

except IndexError:
    print("Element not exist at this index")