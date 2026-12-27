import argparse

parser = argparse.ArgumentParser(description="Meow like a cat")
parser.add_argument("-n", default = 1, help="number of times to meow", type=int)

args = parser.parse_args()

for _ in range(args.n):
    print("Meow")



# python3 08_agrparse.py -h

# python3 08_agrparse.py -n 8