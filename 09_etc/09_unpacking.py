def total(*args, **kwargs):
    print(args)  # tuple
    print(kwargs)  # dict

def total_kw(*args, **kwargs):
    print(args)  # tuple
    print(kwargs)  # dict



total(sickles = 50, knuts = 25)
total(12,34,54,65, sickles = 50, knuts = 25)

print("-----------")

total_kw(12,34)
total_kw(12,34, galleons =100, sickles = 50, knuts = 25)