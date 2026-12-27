def main():
    yell("This", "is","CS50")


def yell(*words):
    # uppercased = list(map(lambda word : word.upper() , words))
    # uppercased = map(str.upper , words)
    uppercased = [word.upper() for word in words]  # This is called List Comprehension in Python.
    print(*uppercased)


if __name__ == "__main__":
    main()



"""

3. Compare three approaches

Approach	        Code
Map	                map(str.upper, words)
Lambda + Map	    list(map(lambda word: word.upper(), words))
List comprehension	[word.upper() for word in words]


All three produce the same output.

"""

