# Statement

"""
A statement is a part of the program which executes something. It often, but not always,
refers to a single command.

For example, print("Hi!") is a statement which prints out a line of text. Likewise, 
number = 2 is a statement which assigns a value to a variable.

"""

# Block

age = 28

if age > 17:
    # beginning of the conditional block
    print("You are of age!")
    age = age + 1
    print("You are now one year older...")
    # end of the conditional block

print("This here belongs to another block")

print(4**3)  # means 4 power 3

print(type("Anna"))
print(type(34.56))
print(type(34))

word = "     Hello      "

print("before trim",len(word)) #length of the string

length = len(word.strip())

print("After trim", length)