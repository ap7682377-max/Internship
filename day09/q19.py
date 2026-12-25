#From a list of numbers, use filter() to select numbers greater than 10, then use map() to double them.
def num():
    numbers = [5, 10, 15, 20, 25, 30, 35]
    result = list(map(lambda x: x * 2, filter(lambda x: x > 10,  numbers)))
    print("Result:", result)
num()