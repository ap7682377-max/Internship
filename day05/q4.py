#Write a program to find the largest element in list without using max().

numbers = [10, 30, 60, 70, 90, 35]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest element:", largest)