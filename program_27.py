#  Write a Python Program to Display Fibonacci Sequence Using Recursion.
'''
 The Fibonacci sequence is a series of numbers in which each number is the sum of the two
 preceding ones, usually starting with 0 and 1. In mathematical terms, it is defined by the
 recurrence relation ( F(n) = F(n-1) + F(n-2) ), with initial conditions ( F(0) = 0 ) and ( F(1) = 1
 ). The sequence begins: 0, 1, 1, 2, 3, 5, 8, 13, 21, and so on. The Fibonacci sequence has
 widespread applications in mathematics, computer science, nature, and art.
'''

def fibo(n):
    if n <= 1:
        return(n)
    else:
        return(fibo(n-1) + fibo(n-2)) 
        
terms = int(input("Enter the number of terms (greater than 0): "))

if terms <= 0:
    print("Please enter a positive integer ")
else:
    print("fibonacci sequence: ")
    for i in range (terms):
        print(fibo(i))