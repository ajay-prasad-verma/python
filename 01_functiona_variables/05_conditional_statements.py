age = int(input("How old are you? "))

if age > 17:
    print("You are of age!")
    print("Here's a copy of GTA6 for you.")

print("Next customer, please!")


#=============================================

name = input("Please tell me your name: ")

if name != 'Jerry':
    soup = int(input("How many portions of soup? "))
    print("The total cost is", 5.90 * soup)
    
print("Next please!")

# if, elif and else


num1 = int(input("Please type in the first number: "))
num2 = int(input("Please type in another number: "))

if num1 > num2:
    print("The greater number was:",num1)
elif num2 > num1:
    print("The greater number was:",num2)
else:
    print("The numbers are equal!")


number = input("Please enter a number") 


#==============Boolean values and Boolean expressions======================

a = 3
condition = a < 5
print(condition)
if condition:
    print("a is less than 5")



# =================================

from math import sqrt

print(sqrt(9))

# ax²+bx+c = 0

"""
Quadratic equation formula
x = (-b ± sqrt(b²-4ac))/(2a).
"""

a = int(input("Value of a: "))
b = int(input("Value of b: "))
c = int(input("Value of c: "))

positive = (-b + sqrt(b*b - 4 * a * c))/(2 * a)

negative = (-b - sqrt(b*b - 4 * a * c))/(2 * a)

print(f"The roots are {positive} and {negative}")


# ======================

def is_even(x):
    if x % 2 == 0:
        return True;
    else:
        return False;


# shoter version

def is_even(x):
    return True if x % 2 == 0 else False   # same like js ternery operator


user = None

print(user)  # None
print(user is None)  # True


x = float('nan')

print(x)  # nan
print(x == x)