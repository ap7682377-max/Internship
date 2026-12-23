#Given a list of numbers, use filter() to keep only multiples of 5.

def multiply_list():
 numbers = [5,10,12,15,20,23,25]
 result = list(filter(lambda x: x % 5 == 0, numbers))
 print("Multiplies of 5:", result)

multiply_list()