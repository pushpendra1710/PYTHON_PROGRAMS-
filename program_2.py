

# Write a python  program  to do arithmetical operations addition.

# ADDITION
num1 = float(input("Enter the first number for addition: "))
num2 = float(input("Enter the second number for addition: "))

sum= num1 +  num2
print(f" sum{num1} + {num2} = {sum}")

# Write a python  program  to do arithmetical operations  division.

# DIVISIONS
num3 = float(input("Enter the first number for DIVISION: "))
num4 = float(input("Enter the second number for DIVISION: "))
if num4 == 0:
    print("Error : Division by zero is not allowed.")
else:
    div= num3 / num4
    print(f" division :{num3} / {num4} = {div}")