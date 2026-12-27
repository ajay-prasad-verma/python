def meow(n : int):
    for _ in range(n):
        print("meow")


number: int = int(input("Number: "))

meow(number)


# mypy 05_type_hints.py 