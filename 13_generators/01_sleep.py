def main():
    n = int(input("WHat's n "))
    for s in star(n):
        print(s)


def star(n):
    for i in range(n):
        yield "*" * (i+1)



if __name__ == "__main__":
    main()