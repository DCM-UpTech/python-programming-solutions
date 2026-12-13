# Temperature Converter
# Topics: float input, arithmetic operators, if/elif/else, formatted output
#
# Converts between Celsius and Fahrenheit for a weather monitoring company.
#   F = (C * 9 / 5) + 32
#   C = (F - 32) * 5 / 9

user = input("Enter your name: ")
temperature = float(input("Enter temperature: "))
conversion_type = input("Enter conversion type "
                        "(Celsius to Fahrenheit / Fahrenheit to Celsius): ")

print(f"\nHello {user}. You selected {conversion_type}.")

if conversion_type == "Celsius to Fahrenheit":
    converted = (temperature * 9 / 5) + 32
    print(f"Converted temperature: {converted:.2f} °F")
elif conversion_type == "Fahrenheit to Celsius":
    converted = (temperature - 32) * 5 / 9
    print(f"Converted temperature: {converted:.2f} °C")
else:
    print("Error: conversion type not recognised.")
