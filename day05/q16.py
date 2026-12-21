#Q16. Write a program to find common elements between two lists.

list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]

common = []

for num in list1:
    for num in list2:
        if num not in common:
            common.append(num)

print("Common elements: ", common)