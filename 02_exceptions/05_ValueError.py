# Meaning: The data type is correct, but the value is invalid.


try:
    x = int("hello")
    print(x)
except ValueError:
    print("X is not an integers")
finally:
    print("Program completed")