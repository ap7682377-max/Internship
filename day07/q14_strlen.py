#Given a list of strings, use filter() to keep only strings with length greater than 4.

def strname_list():
 names = ["Ram", "Shyam", "Lokesh", "Raj", "Ratan"]
 result =list(filter(lambda x: len(x) > 4, names))
 print("Result:", result)

strname_list()