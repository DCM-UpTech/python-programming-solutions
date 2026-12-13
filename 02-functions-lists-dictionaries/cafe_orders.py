# Café Orders
# Topics: lists, append(), while loop, break
#
# Keeps asking for items until the user says "no", then lists the order.

orders = []

while True:
    item = input("Enter item: ")
    orders.append(item)

    continue_order = input("Continue? (yes/no) ")
    if continue_order.lower() == "no":
        break

print("Orders:", orders)
print("Number of items:", len(orders))
