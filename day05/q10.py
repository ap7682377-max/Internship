#Q10. Write a program to count the frequency of a given element in a list.

numbers = [10, 20, 10]

search = 10
count = 0

for num in numbers:
    if num == search:
        count = count + 1

print("Frequency:", count)
