
# while loop

i = 3

while i != 0:
    print(i)
    i -= 1

print("=========================")

# for in loop

for i in [0,1,2,3]:
    print(i)

print("=========================")

for i in range(3):
    print(i)

print("=========================")

for _ in range(3):
    print("Hello")  # if you dont want to use i

print("===========================")
# range(start, stop)

for i in range(2, 6):  
    print(i)
    
print("===========================")
# range(start, stop, step)

for i in range(2, 10, 2):
    print(i)
 
 for i in range(5, 0, -1):
    print(i)

print("==========================")

print("Awesome\n" * 3 , end = "")

print("=========================")

while True:
    n = int(input("Whats's n? "))
    if n > 0:
        break


for _  in range(n):
    print("Good")

# Python uses function-level scope, not block-level scope. that's why n is accessable outside the while loop