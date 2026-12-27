def total(galleons, sickles, knuts = 0):
    return (galleons * 17 + sickles) * 29 + knuts


coins = {"galleons" : 100, "sickles": 50, "knuts": 25}

print(total(galleons = 100, sickles = 50, knuts  = 25))
print(total(galleons = 100, knuts  = 25, sickles = 50))  # order not matter
print(total(galleons = 100, sickles = 50)) 

print(total(**coins),"Knuts")    # unpacking dict paraments, passing all paraments 1000, 50, 25.
