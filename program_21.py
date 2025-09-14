# Write a Python Program to Find LCM.
num1 = int(input("Enter the number: " ))
num2 = int(input("Enter the number: " ))

if num1 > num2:
    greater = num1
else:
    greater = num2
while (True):
    if ((greater % num1 == 0) and (greater % num2 == 0)):
        lcm = greater
        break
    greater += 1
print(" the l.c.m is ",lcm)