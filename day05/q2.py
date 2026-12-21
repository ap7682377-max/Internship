#Q2. Write a program to find the length of a list without using len().

numbers = [10, 20, 30, 40, 50, 60, 70]

count = 0

for num in numbers:
    count = count + 1

print("Length of list:", count)