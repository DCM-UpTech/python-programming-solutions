# Computer Repair Shop
# Topics: input, data types, if/elif/else, f-strings
#
# Books a device repair and gives an estimated cost.
#   Screen -> £85.00   Battery -> £55.50   Software -> £40.00

customer_name = input("Enter customer name: ")
device_name = input("Enter device name: ")
device_age = int(input("Enter device age (in years): "))
repair_type = input("Enter repair type (Screen/Battery/Software): ")

print(f"\nRepair booked for {customer_name}. Device: {device_name} "
      f"({device_age} years old). Repair: {repair_type}.")

if repair_type == "Screen":
    price = 85.00
elif repair_type == "Battery":
    price = 55.50
elif repair_type == "Software":
    price = 40.00
else:
    price = 0.00
    print("Repair type not recognised. Please speak to a technician.")

print(f"Estimated repair cost: £{price:.2f}")
