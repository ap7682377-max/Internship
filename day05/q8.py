#Q8. Write a program to count positive and negative numbers in a list.


numbers = [10, -5, 20, -15, 30, -25]

positive = 0
negetive = 0

for num in numbers:
    if num > 0:
        positive = positive + 1
    elif num < 0:
        negetive = negetive + 1

print("Positive numbers:", positive)
print("Negetive numbers:", negetive)
