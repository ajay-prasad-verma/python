def outer_fn():
    msg = "Hii"

    def inner_fn():
        print(msg)

    return inner_fn


f = outer_fn()

print(f.__name__)

f()