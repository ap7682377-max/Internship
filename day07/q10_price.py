#Given a list of prices, use map() to apply a 10% discount to each price.

def price_list():
 prices = [100, 200, 300, 400, 500]
 result = list(map(lambda x: x * 0.9, prices))
 print("Disconuted prices:", result)

price_list()