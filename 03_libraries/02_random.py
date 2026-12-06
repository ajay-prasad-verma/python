import random

# from random import choice

coinChoice = random.choice(["heads", "tails"])
# coinChoice = choice(["heads", "tails"])

print(coinChoice)

print("-------------------------")

number = random.randint(1,10)

print(number)

print("-------------------------")

cards = ["jack", "queen", "king"]

shufflecard = random.shuffle(cards)  # it doesn't return anyting is mutate the origibal array

print(cards)