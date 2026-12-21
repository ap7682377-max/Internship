#Q9. Write a program to check whether a given number exists in a list.

numbers = [10, 20, 30, 35, 40, 50, 60, 70]

serach = 40
found = False

for num in numbers:
    if num == serach:
        found = True

if found:
    print("Number found")
else:
    print("Number not found")