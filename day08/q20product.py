#Create a class Product with name and price.
#Create a class Order that contains multiple products.
#Add a method to calculate the total order amount.

class Product:
    def _init_(self, name, price):
        self.name = name
        self.price = price


class Order:
    def _init_(self, products):
        self.products = products

    def total_amount(self):
        total = 0

        for p in self.products:
            total = total + p.price

        return total


p1 = Product("Laptop", 50000)
p2 = Product("Mouse", 500)
p3 = Product("Keyboard", 1000)

products = [p1, p2, p3]

o1 = Order(products)

print("Total Order Amount:", o1.total_amount())