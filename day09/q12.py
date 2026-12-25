#Given a list of integers, use filter() to extract all odd numbers.

def num():
    numbers = [10, 15, 20, 25, 30,35]
    result = list(filter(lambda x: x % 2 != 0, numbers))
    print("Odd Numbers:", result)
num()