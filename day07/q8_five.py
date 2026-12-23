#Use map() to add 5 to every element in a list.

def addfive_list():
 numbers = [1, 2, 3, 4, 5]
 result = list(map(lambda x: x + 5, numbers))
 print("Result:", result)

addfive_list()
