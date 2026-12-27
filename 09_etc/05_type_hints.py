def meow(n : int) -> None:    # specifying function return type same like TS returen types
    for _ in range(n):
        print("meow")


number: int = int(input("Number: "))

meow(number)

meows : str = meow(number)

print(meows)
print(type(meows))

# mypy 05_type_hints.py 