try:
    x = int(input("Enter x: "))
    y = int(input("Enter y: "))
    print(x / y)

except ValueError:
    print("Please enter a valid number.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    print("Program finished.")