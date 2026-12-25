#Given a list of integers, use filter() to extract all even numbers

def num_list():
    numbers =[10, 20, 25, 30, 35, 40]
    result = list(filter(lambda x: x % 2 == 0, numbers))
    print("Even NUmbers:", result)
num_list()