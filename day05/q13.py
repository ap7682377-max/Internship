#Q13. Write a program to reverse a list without using slicing or reverse().

numbers = [10, 20, 30, 40, 50, 60]

reverse_list = []

for i in range(len(numbers) -1, -1, -1):
    reverse_list.append(numbers[i])

print("Reverse list: ", reverse_list)