# Gym Membership Costs
# Topics: functions, parameters and return values, while loop, debugging
#
# A gym charges members by membership level. The program prices each visit,
# keeps a running daily total and applies a daily cap.

# Part A - Cost function
def get_membership_cost(level):
    """Return the cost for a membership level (1-4), or 0.0 if invalid."""
    if level == 1:
        return 10.00
    elif level == 2:
        return 15.00
    elif level == 3:
        return 20.00
    elif level == 4:
        return 25.00
    else:
        print("Invalid membership level selected")
        return 0.0


# Tests: expected results 10.0, 25.0, 0.0, 0.0
print(get_membership_cost(1))
print(get_membership_cost(4))
print(get_membership_cost(8))
print(get_membership_cost(0))

# Part B - Daily total with a while loop
total_daily_cost = 0
visit_count = 0

while True:
    level = int(input("Enter membership level (-1 to finish): "))
    if level == -1:
        break

    total_daily_cost += get_membership_cost(level)
    visit_count += 1

print(f"Total daily cost: £{total_daily_cost:.2f}")
print(f"Number of visits: {visit_count}")

# Part C - Debugging: the original code had four errors
#   Line 2: missing colon after the if condition
#   Line 3: used == (comparison) instead of = (assignment)
#   Line 4: joined text and a float with +; fixed with an f-string
#   Line 5: missing closing parenthesis
total_cost = 32.50
if total_cost > 25.00:
    total_cost = 25.00

print(f"Daily cap reached: total is £{total_cost:.2f}")
print("Thank you for visiting")
