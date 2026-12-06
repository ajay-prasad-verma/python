def main():
    hello("World")
    goodby("World")

def hello(name):
    print("hello,", name)


def goodby(name):
    print("goodby,", name)

print("----------------------")
print(__name__)
print("----------------------")


if __name__ == "__main__":
    main()
