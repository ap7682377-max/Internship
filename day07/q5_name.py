
#Use map() to find the length of each string in a list of names

def name_string():
 names = [ "Manas", "Manthan", "Lokesh", "Raj"]
 result = list(map(len, names))

 print("Length", result)
name_string()
