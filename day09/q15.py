#Given a list of numbers, use filter() to extract negative numbers.

def num():
    numbers = [10,-5,20,-15,30,-25]
    result = list(filter(lambda x: x < 0, numbers))
    print("Negetive numbers:", result)
num()