
def hello(name = "world"):
    print("Hello,",name)

name = input("Whats's your name? ")


hello()
hello(name)

# =====================

# greet(name)  # it does't work  here 

def greet(name):
    print("Good Morning", name)


# =====================

def main():
    x = int(input("What's x? "))
    print("x squared is,", square(x))

def square(n):
    return n**2   # also can do pow(n, 2)

main()