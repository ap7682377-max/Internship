#Given a list of numbers, use filter() to extract numbers divisible by 3.
def num():
    numbers = [3,7,9,12,15,18,20]
    result = list(filter(lambda x: x % 3 == 0, numbers))
    print("Divisble by 3:", result)
num()