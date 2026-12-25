#Given two lists of equal length, use map() to create a new list containing the sum of corresponding elements.

def two_lists():
    list1 = [10, 20, 30]
    list2 = [1, 2, 3]

    result = list(map(lambda x, y: x + y, list1, list2))
    print("Sum:", result)
two_lists()