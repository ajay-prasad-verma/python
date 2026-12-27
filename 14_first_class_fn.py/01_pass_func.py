"""

same defincation work in JS too

First-Class Function: In JavaScript, a function is called a first-class function when it can be treated 
like any other value, meaning it can be assigned to a variable, passed as an argument, and returned from 
another function.

"""


def square(n):
    return n*n


f = square(5)

print(square)
print(f)

print("--------------------")

def my_map(func, args_list):
    result = []
    for arg in args_list:
        result.append(func(arg))

    return result



squares = my_map(square, [2,3,4,5])

print(squares)