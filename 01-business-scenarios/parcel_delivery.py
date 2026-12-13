# Parcel Delivery Booking
# Topics: input, data types, if/elif/else, arithmetic operators
#
# Books a delivery and calculates the total from the price per parcel.
#   Standard -> £4.50   Express -> £7.25   Next Day -> £10.00 (per parcel)

customer = input("Enter customer name: ")
destination = input("Enter destination: ")
parcels = int(input("Enter number of parcels: "))
delivery_type = input("Enter delivery type (Standard/Express/Next Day): ")

print(f"\nDelivery booked for {customer} to {destination}. Service: {delivery_type}.")

if delivery_type == "Standard":
    price_per_parcel = 4.50
elif delivery_type == "Express":
    price_per_parcel = 7.25
elif delivery_type == "Next Day":
    price_per_parcel = 10.00
else:
    price_per_parcel = 0.00
    print("Error: delivery type not recognised.")

total = price_per_parcel * parcels
print(f"Total delivery cost: £{total:.2f}")
