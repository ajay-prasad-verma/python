#Variables are needed for various purposes in programming. You can use variables to store any 
#information that will be needed later in the program's execution.

x = None
print(x)  # None

name = input("What is your name? ")

print("Hi, " + name) 


given_name = "Paul"
family_name = "Python"

name = given_name + " " + family_name

print(name)

number1 = 100
number2 = "100"

print(number1 + number1)
print(number2 + number2)


result = 10 * 25

# the following line produces an error
# print("The result is " + result)  #TypeError: unsupported operand type(s) for +: 'str' and 'int'

print("The result is " + str(result))

print("The result is", result)

#  f-strings

print(f"The result is {result}")


name = "Mark"
age = 37
city = "Palo Alto"
print("Hi", name, ", you are", age, "years old. You live in", city, ".")


name = "Tim Tester"
age = 20
skill1 = "python"
level1 = "beginner"
skill2 = "java"
level2 = "veteran"
skill3 = "programming"
level3 = "semiprofessional"
lower = 2000
upper = 3000

print("my name is "+name+", I am", age, "years old\n")
print("my skills are")
print(" -", skill1, "("+level1+")")
print(" -", skill2, "("+level2+")")
print(" -", skill3, "("+level3+")")
print(f"\nI am looking for a job with a salary of {lower}-{upper} euros per month")


number1 = 2.34
number2 = 3.45
number3 = -1.25

mean = (number1 + number2 + number3)/3
print(mean)

