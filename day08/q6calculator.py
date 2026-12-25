#Create a class Calculator with methods:
#add(a, b)
#subtract(a, b)
#multiply(a, b)
#divide(a, b)

class Calculator:
    def add(self, a, b):
        return a + b

    def substaract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        return a / b

c = Calculator()
print("Addition:", c.add(10, 5))
print("Substract:", c.substaract(10, 5))
print("Multiplication:", c.multiply(10, 5))
print("Division:", c.divide(10, 5))

