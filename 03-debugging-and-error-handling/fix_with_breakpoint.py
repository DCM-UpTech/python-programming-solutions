# Debugging with breakpoint()
# Topics: logic errors, the Python debugger (pdb), dictionaries
#
# The original program calculated a shop total with price + quantity,
# which runs without errors but gives the wrong answer (£19.50 instead of £62.00).
#
# How the bug was found:
#   1. Add breakpoint() just before the calculation and run the program.
#   2. At the (Pdb) prompt, inspect the values:  p product, p price, p quantity
#   3. Step to the next line with  n  and check:  p total
#   4. The total is a sum, not a product: the operator should be * not +.

product = {
    "name": "Mouse",
    "price": 15.50,
    "quantity": 4
}

price = product["price"]
quantity = product["quantity"]

# breakpoint()   # uncomment to step through the program in the debugger
total = price * quantity   # fixed: was price + quantity

print("Product:", product["name"])
print(f"Total: £{total:.2f}")   # expected: £62.00
