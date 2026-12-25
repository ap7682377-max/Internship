#From a list of strings, use filter() to select strings longer than 3 characters, then use map() to convert them to lowercase.

def names():
    names = ["Ram", "Kalpesh", "Pratiksha", "Java"]
    result = list(map(lambda x: x.lower(),filter(lambda x: len(x) > 3, names)))
    print("Result:", result)
names()
