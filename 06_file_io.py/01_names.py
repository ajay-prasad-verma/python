# Mode	Meaning
# "r"	Read file
# "w"	Write (overwrites existing content)
# "a"	Append (adds content at the end)
# "x"	Create a new file; error if it already exists
# "r+"	Read and write

# Method	    Purpose
# read()	    Read entire file
# readline()	Read one line
# readlines()	Read all lines into a list
# write()	    Write content
# writelines()	Write multiple strings
# close()	    Close file

name = input("What's your name? ")


# file = open("names.txt", 'w')
# file.write(f"{name}\n")
# file.close()

# it open the file and close automatcally when done

with open("names.txt", "a") as file:
    file.write(f"{name}\n")