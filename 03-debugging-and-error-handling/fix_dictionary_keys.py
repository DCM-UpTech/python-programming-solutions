# Debugging: Dictionary Keys
# Topics: dictionaries, syntax errors, KeyError, case sensitivity
#
# Original (broken) program:
#
#     student = {
#         "name": "Sarah"
#         "age": 21,
#         "course": "Computing"
#     }
#     print(student["Name"])
#
# Error 1: missing comma after "Sarah"                                  -> SyntaxError
# Error 2: the key is "name" (lowercase) but the code asks for "Name"   -> KeyError
#          Dictionary keys are case-sensitive.

# Corrected program
student = {
    "name": "Sarah",
    "age": 21,
    "course": "Computing"
}

print(student["name"])
