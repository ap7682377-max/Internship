#Given a list of numbers, use filter() to extract numbers greater than 50

def num():
    numbers = [10, 55, 30, 70, 75, 90]
    result = list(filter(lambda x: x > 50, numbers))
    print("Numbers greater than 50:", result)
num()