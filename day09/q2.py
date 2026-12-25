#Given a list of integers, use map() to create a new list containing the cube of each number.

def square_num():
    numbers = [1, 2, 3, 4, 5]
    result = list(map(lambda x: x * 3, numbers))
    print("Cube:", result)
square_num()