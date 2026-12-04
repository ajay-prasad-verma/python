# You can combine conditions with the logical operators and and or

number = int(input("Please type in a number: "))

if number >= 5 and number <= 8:
    print("The number is between 5 and 8")


number = int(input("Please type in a number: "))

if number < 5 or number > 8:
    print("The number is not within the range of 5 to 8")


# ================================

# Write your solution here

points = int(input("How many points [0-100]: "))

if points < 0 or points > 100:
    print("Grade: impossible!")
elif points >= 0 and points <= 49:
    print("Grade: fail")
elif points >= 50 and points <= 59:
    print("Grade: 1")
elif points >= 60 and points <= 69:
    print("Grade: 2")
elif points >= 70 and points <= 79:
    print("Grade: 3")
elif points >= 80 and points <= 89:
    print("Grade: 4")
elif points >= 90 and points <= 100:
    print("Grade: 5")