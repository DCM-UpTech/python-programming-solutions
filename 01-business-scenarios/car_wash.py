# Car Wash Booking
# Topics: input, data types, if/elif/else, string methods, formatted output
#
# Books a wash and prints a summary.
#   Basic -> £8.00   Standard -> £12.50   Premium -> £20.00

customer_name = input("Enter customer name: ")
car_registration = input("Enter car registration: ")
car_age = int(input("Enter car age (in years): "))
wash_type = input("Enter wash type (Basic/Standard/Premium): ").lower()

if wash_type == "basic":
    price = 8.00
elif wash_type == "standard":
    price = 12.50
elif wash_type == "premium":
    price = 20.00
else:
    price = None

if price is None:
    print("Invalid wash type.")
else:
    print("\n--- Car Wash Summary ---")
    print(f"Customer: {customer_name}")
    print(f"Car registration: {car_registration.upper()}")
    print(f"Car age: {car_age} years")
    print(f"Wash type: {wash_type.capitalize()}")
    print(f"Total price: £{price:.2f}")
