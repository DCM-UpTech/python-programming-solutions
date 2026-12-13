# Product Stock
# Topics: dictionaries, choosing data types (str, float, int)
#
# Stores a computer shop product in a dictionary and reports its stock value.

name = input("Product name: ")
price = float(input("Price: £"))
quantity = int(input("Quantity: "))

product = {
    "name": name,
    "price": price,
    "quantity": quantity
}

print(product)
print(f"Stock value: £{product['price'] * product['quantity']:.2f}")
