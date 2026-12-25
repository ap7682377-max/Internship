#From a list of integers, use filter() to select even numbers, then use map() to square them.

def num_list():
    numbers = [1, 2, 3, 4, 5, 6]
    result = list(map(lambda x: x * x, filter(lambda x: x % 2 == 0, numbers)))
    print("Result:", result)
num_list()