import sys

print("complete,", sys.argv)  # it give us list
print("complete", sys.argv[1:])  # slice first element

print("---------------------------------")

try:
    print("hello, my name is,", sys.argv[1])
except IndexError:
    print("You did't write anyting")


print("---------------------------------")

if len(sys.argv) < 2:
    print("You did't write anyting")
elif len(sys.argv) > 2:
    print("you have enter more then one words" )
else:
    print("hello, my name is,", sys.argv[1])

print("---------------------------------")

# if any condition geting failed then program exit and print msg

if len(sys.argv) < 2:
    sys.exit("You did't write anyting")
elif len(sys.argv) > 2:
    sys.exit("you have enter more then one words" )

print("hello, my name is,", sys.argv[1])


print("---------------------------------")



# ajayprasadverma@Ajays-MacBook-Air 03_libraries % python3 04_sys.py Ajay  
# hello, my name is, ['04_sys.py', 'Ajay']
# hello, my name is, Ajay


# during running the python code the text we pass afetr file name will accessable by sys.argv (argv => argument vector)