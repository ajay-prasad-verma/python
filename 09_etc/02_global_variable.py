"""
In Python, a global variable is a variable declared outside a function. It can be accessed 
from anywhere in the module, including inside functions.

If you want to modify a global variable inside a function, use the global keyword.

"""

balance = 0

def main():
    print("Balance", balance)
    deposit(100)
    withdraw(50)
    print("Balance", balance)


def deposit(n):
    global balance
    balance += n

def withdraw(n):
    global balance
    balance -= n


main()