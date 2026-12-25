#Create a class Person with attributes: name and age.
#Create an object and print its details.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

p1 = Person("Kalpesh", 20)
p1.display()

        