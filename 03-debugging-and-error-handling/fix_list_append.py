# Debugging: List Append
# Topics: syntax errors, lists, append()
#
# Original (broken) program:
#
#     numbers = []
#     for i in range(5)
#         number = int(input("Enter a number: "))
#         number.append(number)
#     print(numbers)
#
# Error 1: the for statement is missing a colon (:)                 -> SyntaxError
# Error 2: append() is called on the integer number, not the list   -> AttributeError
#          It should be numbers.append(number)

# Corrected program
numbers = []

for i in range(5):
    number = int(input("Enter a number: "))
    numbers.append(number)

print(numbers)
