#Given a list of numbers, use filter() to select numbers greater than 10, then use map() to double them.

def greaternum_list():
 numbers = [5, 10, 15, 20, 25, 30]
 filtered = list(filter(lambda x: x > 10,numbers))
 result = list(map(lambda x: x * 2,filtered))
 print("Result:", result)

greaternum_list()