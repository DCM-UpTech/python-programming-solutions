# Cinema Tickets
# Topics: input, data types, if/elif/else, None, string methods, f-strings
#
# Prices a cinema ticket by type and prints a customer summary.
#   Standard -> £8.50   Premium -> £12.00   VIP -> £18.50

customer_name = input("Enter customer name: ")
age = int(input("Enter customer age: "))
film_name = input("Enter film name: ")
ticket_type = input("Enter ticket type (Standard/Premium/VIP): ").lower()

if ticket_type == "standard":
    price = 8.50
elif ticket_type == "premium":
    price = 12.00
elif ticket_type == "vip":
    price = 18.50
else:
    price = None

if price is None:
    print("Invalid ticket type.")
else:
    print(f"Customer: {customer_name} (age {age})")
    print(f"Film: {film_name}")
    print(f"Ticket type: {ticket_type.capitalize()}")
    print(f"Price: £{price:.2f}")  # :.2f shows two decimal places, e.g. £8.50
