#Given a list of prices, use map() to increase each price by 10%.

def price():
    prices = [100, 200, 300, 400]
    result = list(map(lambda x : x * 1.10, prices))
    print("Updated Prices:", result)
price()