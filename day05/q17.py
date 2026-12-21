#Q17. Write a program to merge two lists into a single list.

list1 = [10, 20, 30, 40]
list2 = [50, 60, 70, 80]
#(method) def append(
# object: Any,
# /
#) -> None

#Append object to the end of the list.

merge = []

for num in list1:
    merge .append(num)

for num in list2:
    merge .append(num)

print("Merged list:", merge)