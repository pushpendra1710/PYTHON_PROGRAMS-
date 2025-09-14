# Write a python program to check armstrong number?
'''
 Armstrong Number:
 It is a number that is equal to the sum of its own digits, each raised to a power equal to the
 number of digits in the number.
 For example, let's consider the number 153:
* It has three digits (1, 5, and 3).
* If we calculate (1+5+3)cube ever number  , we get 1+125+27, which is equal to /153.
 So, 153 is an Armstrong number because it equals the sum of its digits raised to the power
 of the number of digits in the number.
 Another example is 9474:
* It has four digits (9, 4, 7, and 4).
* If we calculate equal to (9+4+7+4)square of ever number 
9474, we get 6561 + 256 +2401 +256, which is also equal to 9474.
 Therefore, 9474 is an Armstrong number as well '''
 
num = int(input("Enter a number:"))

#Calculate the number of digits in num 
num_str=str(num)
num_digits =len(num_str)

#Initialize variables
sum_of_powers=0
temp_num=num

# calculate the sum of digits raised to the power of num_digits
while temp_num>0:
    digit = temp_num%10
    sum_of_powers += digit ** num_digits
    temp_num //= 10
    
# check if it's an armstrong number 
if sum_of_powers == num:
    print (f"{num}is an armstrong number.")   
else:
    print (f"{num}is not an armstrong number.")
    