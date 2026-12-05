name = input("Whats's your name? ")

match name:
    case "Harry":
        print("Harry House")

    case "Hermione":
        print("Harry Ouser")

    case "Ron":
        print("Harry House")

    case "Draco":
        print("Slytherin")

    case _:
        print("Who?")


# ===================

match name:
    case "Harry" | "Hermione" | "Ron":
        print("Harry House")

    case "Draco":
        print("Slytherin")

    case _:
        print("Who?")