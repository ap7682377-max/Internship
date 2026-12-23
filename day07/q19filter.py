#From a list of strings, use filter() to select strings longer than 3 characters, then use map() to convert them to uppercase

def string_list():
 names = ["Ram", "Shyam", "Kalpesh", "Manthan"]
 filtered = list(filter(lambda x: len(x)>3, names))
 result = list(map(str.upper, filtered))
 print("Result:", result)

string_list()  