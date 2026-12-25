#Create a class Address with city and state.
#Create a class Person that has an Address object.
#Display person and address details.

class Adderess:
    def __init__(self, city, state):
        self.city = city
        self.state = state

class Person:
    def __init__(self, name, adderss):
        self.name = name
        self.address = adderss

    def display(self):
        print("Name:", self.name)
        print("City:", self.address.city)
        print("State:", self.address.state)

a1 = Adderess("Ichalkaranji, Kabnur", "Maharashtra")
p1 = Person("Kalpesh", a1)

p1.display()
        
        