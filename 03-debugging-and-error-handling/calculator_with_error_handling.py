# Calculator with Error Handling
# Topics: functions, try/except, ValueError, ZeroDivisionError, while loop
#
# A calculator that handles invalid numbers and division by zero
# with friendly messages instead of crashing.

def calculator():
    """Ask for two numbers and an operator, and return the result or an error message."""
    try:
        x = int(input("Enter value for x: "))
        y = int(input("Enter value for y: "))
        operator = input("Enter operator (+, -, *, /): ")

        if operator == "+":
            return x + y
        elif operator == "-":
            return x - y
        elif operator == "*":
            return x * y
        elif operator == "/":
            return x / y
        else:
            return "Invalid operator"

    except ValueError:            # the user typed something that is not a whole number
        return "Please enter a valid whole number"
    except ZeroDivisionError:     # the user tried to divide by zero
        return "Cannot divide by zero"


while True:
    result = calculator()
    print("Result:", result)

    again = input("Type 'yes' to continue or anything else to stop: ")
    if again.lower() != "yes":
        break
