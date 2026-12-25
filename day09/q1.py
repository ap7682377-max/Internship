#Given a list of integers, use map() to create a new list containing the square of each number

def num():
    numbers = [1,2,3,4,5]
    result = list(map(lambda x: x * x, numbers))
    print("Square:", result)
num()