# Meaning: An operation is performed on an incompatible data type.

try:

    x = "10"
    y = 5

    print(x + y)

except TypeError:
    print("incompatible data type")