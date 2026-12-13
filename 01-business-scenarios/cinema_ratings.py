# Cinema Rating System
# Topics: functions, lists, built-in functions (max, min, sum, len), validation, debugging
#
# A cinema collects audience ratings from 0 to 10 and needs a short report.

# Part A - Analyse a list of ratings
def analyse_ratings(rating_list):
    """Print the highest, lowest and average rating in a list."""
    highest = max(rating_list)
    lowest = min(rating_list)
    average = sum(rating_list) / len(rating_list)

    print("Highest rating:", highest)
    print("Lowest rating:", lowest)
    print(f"Average rating: {average:.2f}")


analyse_ratings([8, 6, 9, 7])

# Part B - Debugging: the original report had four errors
#   - used an undefined name (rating) instead of rating_list
#   - accessed items with () instead of [i]
#   - joined text and a number with +
#   - the average and final print were indented inside the loop
rating_list = [8, 6, 9, 7]

for i in range(len(rating_list)):
    print("Rating:", rating_list[i])

average = sum(rating_list) / len(rating_list)
print("The average rating is:", average)

# Part C - Validate a new rating (0 to 10 inclusive) before storing it
rating_list = []
rating = int(input("Enter rating (0-10): "))

if 0 <= rating <= 10:
    print("Rating accepted")
    rating_list.append(rating)
else:
    print("Error: invalid rating. Please enter a value between 0 and 10.")

print("Stored ratings:", rating_list)
