#Use filter() to extract numbers greater than 50 from a list.

def greaternum_list():
 numbers = [10, 20, 30, 60, 75, 90]
 result = list(filter(lambda x: x > 50, numbers))
 print("Numbers greter than 50:", result)

greaternum_list()