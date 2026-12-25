#Given a list of integers, use map() to convert all numbers into strings.

def int_num():
    numbers = [10,20,30,40]
    result = list(map(str, numbers))
    print("String list:", result)
int_num()