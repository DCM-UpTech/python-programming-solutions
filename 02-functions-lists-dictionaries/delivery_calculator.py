# Delivery Calculator
# Topics: functions, return values, comparison operators, if/elif/else
#
# Prices a parcel by weight:
#   up to 2 kg -> £4.50   up to 5 kg -> £7.50   heavier -> £12.00

def calculate_delivery(weight):
    """Return the delivery price for a parcel weight in kg."""
    if weight <= 2:
        return 4.50
    elif weight <= 5:
        return 7.50
    else:
        return 12.00


weight = float(input("Enter parcel weight (kg): "))
cost = calculate_delivery(weight)
print(f"Delivery cost: £{cost:.2f}")
