# Write a python program to calculate the natural logarithm of any number.
'''
 The natural logarithm, often denoted as , is a mathematical function that represents the
 logarithm to the base , where  is the mathematical constant approximately equal to
 . In other words, for a positive number , the natural logarithm of  is the exponent
 that satisfies the equation 
 e^y= x.
 x
 Mathematically, the natural logarithm is expressed as:
 ln(x)
 It is commonly used in various branches of mathematics, especially in calculus and
 mathematical analysis, as well as in fields such as physics, economics, and engineering.
 The natural logarithm has properties that make it particularly useful in situations involving
 exponential growth or decay.
'''

import math 
num = float (input("Enter a number: "))

if num <= 0:
    print("Please enter a positive number.")
else:
    result = math.log(num)
    print(f"The natural logarithm of {num} is: {result}")