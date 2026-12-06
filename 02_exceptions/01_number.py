
try:
    # Code that might raise an exception

except ValueError:
    # Runs if ValueError occurs

else:
    # Runs only if no exception occurs

finally:
    # Always runs


# AttributeError	Attribute or method doesn't exist	"hello".push()
# FileNotFoundError	File doesn't exist	open("abc.txt")
# ImportError	Import cannot be completed	Importing an unavailable name
# ModuleNotFoundError	Module isn't found	import unknown_module
# SyntaxError	Invalid Python syntax	if True print("Hi")
# IndentationError	Incorrect indentation	Unexpected indentation
# RuntimeError	General runtime error	An operation fails at runtime
# OverflowError	Numeric operation exceeds limits	Extremely large numeric conversion in certain operations

# try:

#     x = int(input("What's x? "))

# except ValueError:
#     print("x is not an integer")
# else:   #if not break anyting them run else other wise throw exception
#     print(type(x))
#     print("x is",x)