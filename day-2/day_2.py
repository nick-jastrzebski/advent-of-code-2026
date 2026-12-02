"""Advent of Code Day 2 Challenge"""

import os
import dotenv
import requests

# Load cookie value from .env file
dotenv.load_dotenv()

# Define function for downloading input data
def get_input_data(year, day):
    """Dynamically pulls the input value for the signed in user"""
    url = f"https://adventofcode.com/{year}/day/{day}/input"
    cookie_value = os.getenv('COOKIE')
    response = requests.get(
        url=url,
        timeout=10,
        headers={
            "Cookie" : cookie_value
        }
    ).text
    return response


# Download the input data
program = get_input_data(2026,2)

# Define helper functions
def find_waypoint(waypoint_order, waypoint):
    """Returns the position of a given waypoint in the order as an integer"""
    return waypoint_order.find(waypoint)

def get_colour_count(string, colour):
    """Returns the number of instances a colour appears in the program list"""
    return string.count(colour)

# Assign static starting variables
WAYPOINT_ORDER="roygbv"
STARTING_WAYPOINT="r"

##### PART 1 #####

# Initialise variables
distance_travelled = 0
current_waypoint = STARTING_WAYPOINT

# For each instruction in the program
for w in program:
    # Find our current position
    current_position = find_waypoint(WAYPOINT_ORDER, current_waypoint)
    # Find the position of the instruction in the program
    next_position = find_waypoint(WAYPOINT_ORDER, w)

    # If the next colour doesn't wrap back around the list, simply calculate the position difference
    if current_position < next_position:
        distance_travelled += next_position - current_position
    # If the next colour is the same, add 6
    elif current_position == next_position:
        distance_travelled += 6
    # If the next colour does wrap back around the list, take the full
    # 6 distance and subtract the different between the current and next position
    elif current_position > next_position:
        distance_travelled += 6 - (current_position - next_position)
    # This can never fire, but I prefer the expliciton elif declarations for clarity
    else:
        print("This didn't work")

    # Update the current waypoint to be our new colour so
    # the loop can continue through the program list
    current_waypoint = w

# Report result
print("Part 1 distance travelled:",distance_travelled)

###### PART 2 #####

# Not actually needed, but this is the order they would be in
NEW_ORDER = "rvbgyo"

# Initialise distance variable
total_distance = 0

# For each colour...
for c in NEW_ORDER:
    # Count how many times it appears in the program
    count = get_colour_count(program, c)

    print("Colour:",c," count:",count)

    if count ==0 :
        # Account for yellow, which doesn't exist in the program
        colour_distance = 0
    else:
        # Otherwise, take the total, multiply by 6 and subtract one to account
        # for the hop to the next colour
        # The same as ignoring the starting point, multiply by six then add 5 for
        # the hop to the next colour
        colour_distance = ((count) * 6)-1

    # Increment the total distance
    total_distance += colour_distance

print("Part 2 distance travelled:", total_distance)
