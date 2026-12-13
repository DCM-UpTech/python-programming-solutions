# Product Discount
# Topics: float input, arithmetic and comparison operators, if/else
#
# Customers who spend £100 or more get a 10% discount.

customer = input("Enter your name: ")
total_purchase = float(input("Enter total amount: £"))

if total_purchase >= 100:
    discount = total_purchase * 0.10
else:
    discount = 0

final_price = total_purchase - discount

print("Customer:", customer)
print(f"Purchase: £{total_purchase:.2f}")
print(f"Discount: £{discount:.2f}")
print(f"Final price: £{final_price:.2f}")
