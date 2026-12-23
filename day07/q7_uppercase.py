#Use map() to convert a list of strings to uppercase.

def uppercase_list():
 names = ["Ram", "Shyam", "Amit"]
 result = list(map(str.upper, names))
 print("Upper case:", result)

uppercase_list()

