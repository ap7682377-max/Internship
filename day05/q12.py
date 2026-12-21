#Q12. Write a program to create a new list containing only numbers greater than 10.

numbers = [5, 12, 15, 18, 8, 9, 7, 25, 30, 555]

new_list = []

for num in numbers:
    if num > 10:
        new_list.append(num)


print("Numbers greater than 10:", new_list)