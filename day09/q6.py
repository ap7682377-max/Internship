#Given a list of strings, use map() to convert all strings to uppercase.
def names():
 names = ["python", "java", "mysql"]
 result = list(map(lambda x: x.upper(), names))
 print("Uppercase:", result)

names()

