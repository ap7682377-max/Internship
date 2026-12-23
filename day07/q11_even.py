#Use filter() to create a list of even numbers from a given list.

def even_list():
 numbers =[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 result = list(filter(lambda x: x % 2 == 0, numbers))
 print("Even numbers:", result)

even_list()