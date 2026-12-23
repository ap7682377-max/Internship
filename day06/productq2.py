#Create a dictionary containing product names and quantities.
#Allow the user to purchase products.
#Reduce the available quantity.
#Display products that are out of stock.

products = {
    "Laptop": 10,
    "Mobile": 20,
    "Computer": 18,
    "LED TV": 25,
}

print("Availible Products:")
print(products)

product=input("Enter product name:")
quanyity= int(input("Enter quantity:"))

if product in products:
    if products[product] >= quanyity:
        products[product]-= quanyity
        print("Purchase successful!")
    else:
        print("Insuuficient stock!:")
else:
    print("Product not found!:")

print("\nUpdated inventory!:")
print(products)

print("\n Out of Stock Products:")

for name, qty in products.items():
    if qty == 0:
        print(name)

