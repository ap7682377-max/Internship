#Given a list of numbers, use map() to return a list where each number is multiplied by 5.

def num_list():
    numbers = [1, 2, 3, 4, 5]
    result = list(map(lambda x: x * 5, numbers))
    print("Result", result)
num_list()
