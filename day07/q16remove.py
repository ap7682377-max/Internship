#Use filter() to remove empty strings from a list.

def remove_list():
 names = ["Ram", "Shyam", "Vishal", "Kumar"]
 result = list(filter(None, names))
 print("Result", result)

remove_list()
