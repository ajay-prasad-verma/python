# The data type of an operand usually determines the data type of the result

# if two integers are added together, the result will also be an integer. 

print(2 + 3 * 3)
print((2 + 3) * 3)

#  If a floating point number is subtracted from another floating point number, the result is a floating point number.

print(56.34 - 23.45)
print(75.76 - 6.76)

# In fact, if a single one of the operands in an expression is a floating point number, the result will also be a floating point number, regardless of the other operands. Division / is an exception to this rule.

print(56 - 23.45)
print(75.3 * 6)

# Division / is an exception to this rule. Its result is a floating point number, even if the operands are integers. For example 1 / 5 will result in the floating point number 0.2.

x = 3
y = 2

print(f"/ operator {x/y}")
print(f"// operator {x//y}")  # Bhagfal (Quotient) — round down (floor).
print(f"% operator {x%y} ")   # Sheshfal (Remainder) — division ke baad bacha hua number.


input_str = input("Which year were you born? ")
year = int(input_str)

# year = int(input("Which year were you born? "))

print(f"Your age at the end of the year 2026: {2026 - year}")


height = float(input("What is your height? "))
weight = float(input("What is your weight? "))

height = height / 100
bmi = weight / height ** 2

print(f"The BMI is {bmi}")
print(f"The BMI is {bmi:.2f}")  # f"{number:.nf}",  n = any number
print(f"The BMI is {round(bmi, 3)}")  # round 
print(f"The BMI is {round(bmi)}")  # round 