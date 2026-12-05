name = input("What is your name? ")

print("Hi there, " + name)

print("Hi, " + name + "!")

print(name + " is quite a nice name.")

#=========================================

name = input("What is your name? ")
email = input("What is your email address? ")
nickname = input("What is your nickname? ")

name = name.strip()  # Remove whitespace from the string

name = name.capitalize()  # capitalized first letter

name = name.title()  # capitalized first letter

print("Let's make sure we got this right")
print("Your name: " + name)
print("Your email address: " + email)
print("Your nickname: " + nickname)


print("Hello,", name, sep="??")   # sep = Ovverright the blank space with seperater