#Use filter() to extract positive numbers from a list.

def posnum_list():
 numbers = [-10, -5, 5, 2, 3, 4]
 result = list(filter(lambda x: x > 0, numbers))
 print("Positive numbers:", result)

posnum_list()