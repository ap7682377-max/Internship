#Q5. Write a program to find the smallest element in a list without using min().

numbers = [10, 20, 25, 70, 80, 90]

smallest = numbers[0]
for num in numbers:
    if num < smallest:
        largest = num

print("Smallest element", smallest)