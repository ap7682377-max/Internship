#Create a class Temperature with a Celsius value.
#Add a method to convert it to Fahrenheit

class Temprature:
    def __init__(self, celcius):
        self.celcius = celcius

    def convert(self):
        return (self.celcius * 9/5) + 32

t1 = Temprature(37)
print("Fahrenite:", t1.convert())
        