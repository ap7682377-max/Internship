#Q11. Write a program to create a new list containing only even numbers from an existing list.

numbers = [10, 15, 20, 25, 30, 35]

even_list = []

for num in numbers:
    if num % 2 == 0:
       even_list.append(num)

print("Even numbers:", even_list)