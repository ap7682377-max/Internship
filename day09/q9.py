#Given two lists of equal length, use map() to create a new list containing the product of corresponding
#elements

def two_list():
    list1 = [2, 3, 4]
    list2 = [5, 6, 7]
    result = list(map(lambda x, y: x * y, list1, list2))
    print("Product:", result)
two_list()

