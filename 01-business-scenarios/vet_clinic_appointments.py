# Vet Clinic Appointments
# Topics: input, data types, f-strings, if/elif/else, for loop
#
# A veterinary clinic needs a small program to book appointments,
# price them by type and total a set of vaccination bookings.

# Part A - Book an appointment
owner_name = input("Enter owner's name: ")
pet_name = input("Enter pet's name: ")
pet_age = int(input("Enter pet's age: "))
appointment_type = input("Enter appointment type (Vaccination/Check-up/Grooming): ")

print(f"Appointment confirmed for {owner_name}'s pet {pet_name} (age {pet_age}). "
      f"Booked in for: {appointment_type}.")

# Part B - Price the appointment
if appointment_type == "Vaccination":
    price = 35.00
elif appointment_type == "Check-up":
    price = 45.50
elif appointment_type == "Grooming":
    price = 28.75
else:
    price = 0.0
    print("Appointment type not recognised. Please check with reception.")

print(f"Total cost for this appointment: £{price:.2f}")

# Part C - Total for three vaccination bookings (£35.00 each)
VACCINATION_PRICE = 35.00
total = 0

for i in range(3):
    owner_name = input(f"Enter owner's name for booking {i + 1}: ")
    total += VACCINATION_PRICE

print(f"Total for 3 vaccinations: £{total:.2f}")
