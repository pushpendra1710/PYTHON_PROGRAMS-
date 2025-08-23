
# Write a python program to display the multiplication table.

num = int(input("Enter a display multiplication number :"))

for i in range(1, 11):
    total = num * i
    print(f"{num} * {i} = {total}")