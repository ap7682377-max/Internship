#Create a tuple of 15 numbers and display only the even numbers.

numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15)

print("Original Tuple:", numbers)

print("Even numbers:")

for i in numbers:
    if i % 2 == 0 :
        print(i)