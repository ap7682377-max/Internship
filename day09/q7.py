#Given a list of names, use map() to return the length of each name
def fun_names():
 names = ["Ram", "Kalpesh", "Pratiksha"]
 result = list(map(len, names))
 print("Name Length:", result) 
fun_names()