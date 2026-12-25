#Create a class Item with name and price.
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.

class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Cart:
    def __init__(self, items):
        self.items = items

    def total_price(self):
        total = 0
        for item in self.items:
            total += item.price
        return total

i1 = Item("Pen", 10)
i2 = Item("Bag", 500)
i3 = Item("Book",50)

c1 = Cart([i1, i2, i3])
print("TOtal Price:", c1.total_price())

        

        