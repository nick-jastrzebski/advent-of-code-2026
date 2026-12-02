"""Advent of Code Day 2 Challenge"""

with open("day-2/input",
          mode="r",
          encoding="utf-8"
          ) as f:
    program = f.read()

def find_waypoint(waypoint_order, waypoint):
    """Returns the position of a given waypoint in the order as an integer"""
    position = waypoint_order.find(waypoint)
    return position

def get_colour_count(string, colour):
    """Returns the number of instances a colour appears in the program list"""
    return string.count(colour)

WAYPOINT_ORDER="roygbv"
STARTING_WAYPOINT="r"

##### PART 1 #####

distance_travelled = 0
current_waypoint = STARTING_WAYPOINT

#sample_program = "vvvvvv"

for w in program:
    current_position = find_waypoint(WAYPOINT_ORDER, current_waypoint)
    next_position = find_waypoint(WAYPOINT_ORDER, w)

    if current_position < next_position:
        distance_travelled += next_position - current_position
    elif current_position == next_position:
        distance_travelled += 6
    elif current_position > next_position:
        distance_travelled += 6 - (current_position - next_position)
    else:
        print("This didn't work")

    current_waypoint = w

print("Part 1 distance travelled:",distance_travelled)

###### PART 2 #####

total_distance = 0
NEW_ORDER = "rvbgyo"

for c in NEW_ORDER:
    count = get_colour_count(program, c)

    print("Colour:",c," count:",count)

    if count ==0 :
        # Account for yellow, which doesn't exist in the program
        colour_distance = 0
    else:
        # Otherwise, take the total, multiply by 6 and subtract one to account
        # for the hop to the next colour
        # The same as ignoring the first point, multiply by six then add 5 for
        # the hop to the next colour
        colour_distance = ((count) * 6)-1

    # Increment the total distance
    total_distance += colour_distance

print("Part 2 distance travelled:", total_distance)
