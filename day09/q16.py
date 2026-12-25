#Given a list of strings, use filter() to keep only strings with length greater than 4.

def names():
    names = ["C", "Python", "Java", "Computer"]
    result = list(filter(lambda x: len(x) > 4, names))
    print("Strings:", result)
names()
