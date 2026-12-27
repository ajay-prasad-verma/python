"""

first , _ = input("Whats your name? ").split(" ")
print(f"Hello {first}")

"""

def total(galleons, sickles, knuts):
    return (galleons * 17 + sickles) * 29 + knuts


coins = [100, 50, 25]

print(total(*coins),"Knuts")    # unpacking array paraments, passing all paraments 1000, 50, 25 and its also work with tuples


