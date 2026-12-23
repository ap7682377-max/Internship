#Use map() to calculate the cube of each number in a list.

def calculate_list():
 numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 result = list(map(lambda x: x ** 3, numbers))
 print("Cube:", result)

calculate_list()