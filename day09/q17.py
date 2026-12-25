#Given a list of strings, use filter() to remove empty strings.

def names():
    names = ["Python","", "Java", "", "Mysql"]
    result = list(filter(lambda x: x != "", names))
    print("Result:", result)
names()