#Given two lists of numbers, use map() to create a new list containing the sum of corresponding elements.

def addtwo_list():
 list1 = [1,2,3,4,5]
 list2 = [6,7,8,9,10]
 result = list(map(lambda x, y: x + y, list1, list2))
 print("Sum:", result)
addtwo_list()