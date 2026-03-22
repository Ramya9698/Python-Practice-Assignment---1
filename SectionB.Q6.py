# Q6. Type Conversion Errors MEDIUM 6 pts

# BUG 1 — find and fix:
print("My age is: " + 25)
# Error: can only concatenate str (not "int") to str 
# Fix: 
print("My age is: " + str(25))


# BUG 2 — find and fix:
age = input("Age: ")
print("Next year: " + age + 1)
# Error: can only concatenate str (not "int") to str
# Fix: 
age = int(input("Age: "))
print("Next year: " + str(age + 1))



# BUG 3 — find and fix:
x = int("three")
# Error: invalid literal for int() with base 10: 'three' 
# Fix: 
x = int("3")



# BUG 4 — find and fix:
num = input("Enter number: ")
result = num * 2
print("Double:", result) # user types 5, but prints 55 not 10
# Error: input() returns a string, so "5" * 2 repeats the string → "55".
#Fix:
num = int(input("Enter number: "))
result = num * 2
print("Double:", result)

