"""
Notice the function always rounds down, and not according to the rounding rules 
in mathematics. This is an example of a floor function.
"""

num = 8.99

print(int(num))

number = float(input("Please type in a number:  "))

intNumber = int(number)

print("Integer part:", intNumber)
print("Decimal part:", number - intNumber)