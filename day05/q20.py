#Q20. Write a program to find the second largest element in a list.

numbers = [10, 90, 50, 70, 20]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

second = None
for num in numbers:
    if num < largest:
        if second is None or num > second:
            second = num

if second is not None:
    print("Second largest: ", second )

else:
    print("Second largest does not exist:")
    
