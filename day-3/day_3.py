"""Advent of Code Day 3 Challenge"""

import os
from itertools import combinations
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

def number_of_pairs(count):
    """Count how many possible pairs of trees there are given the count"""
    return int((count * (count-1))/2)

# Download the input data
d = get_input_data(2026,3).splitlines()

##### PART 1 #####
## Approach ##
# Take each line and find each pair of trees.
# Each tree can have more than one other tree to pair with.
# But we shouldn't double count (use the top left corner as the first point to avoid doubling up).
# These form the top edge of the square.
# For each of these trees, check their columns for corresponding pairs of trees.
# These form the bottom edge.

data = []

# Check each row
for r_idx,r in enumerate(d):
    tree_count = r.count("#")
    tree_pairs = number_of_pairs(tree_count)

    # Get the position of each tree in the row
    tree_positions = []
    for c_idx, t in enumerate(r):
        if t =="#":
            tree_positions.append(c_idx)
    # Use combinations to get all possible combinations of the list of tree positions
    # get positions of each pair
    position_pairs = list(combinations(tree_positions,2))
    # Validate combinations has returned the number expected
    if len(position_pairs) != tree_pairs:
        raise ValueError("Number of pairs does not match expected value.")

    # Output the pairs to a dictionary for the next stage
    r_data = {
        "row" : r_idx,
        "position_pairs" : position_pairs
    }
    data.append(r_data)

# Initialise our count of squares variable
square_count = 0

# For each row...
for r_idx, r in enumerate(data):
    # Check against every other row...
    for i, row in enumerate(data):
        # Which is further down the input...
        if r_idx < i:
            # Create friendly variables to work with
            top_row = r_idx
            top_row_pairs = data[top_row]['position_pairs']

            bottom_row = i
            bottom_row_pairs = data[bottom_row]["position_pairs"]

            # Keep only SQUARE corners where row_distance = column distance
            row_distance = bottom_row - top_row
            top_square_pairs = []
            # for each pair in the top row
            for p in top_row_pairs:
                # check the distance between each pair
                column_distance = p[1]-p[0]
                # if it's the same as the distance in the rows, we have a square
                if column_distance == row_distance:
                    top_square_pairs.append(p)

            # our total matches are when we have the same pair of trees in both rows
            total_matching_positions = len(set(top_square_pairs) & set(bottom_row_pairs))

            square_count += total_matching_positions

print("Part 1 result:",square_count)


##### Part 2: pythagoras babyee #####

# Take our data from part one and evaluate in a similar way.
# This time, rather than a straight a-b approach,
# we need to take the coordinates of each point and use pythagorean calucations to
# ensure we have a square, even if the side lengths aren't integar values

# I can't reuse much from part 1 actually.
# New plan:
## create a list of coordinates of every tree.
## use combinations to create sets of four.
## Use pythagorean theorem to evaluate each set of four coordinates
## If they form a square, keep the entry, otherwise discard.
## Count the length of our resulting list.

tree_coords = []

for r_idx,r in enumerate(d):
    # Get the position of each tree in the row
    for c_idx, t in enumerate(r):
        if t =="#":
            # get the coordinate (row index and column index) for the tree
            coord = (r_idx, c_idx)
            # add it to our list
            tree_coords.append(coord)

print("Number of trees:",len(tree_coords))

## The below approach doesn't practically work because it
# creates too many sets of coordinates to check.
## With 1466 trees, we end up with ~ 200 billion potential
# quadrilaterals, which is just a bit silly.
## On the sample maps, the results were correct but it just doesn't scale.

# possible_squares = []

# Check if three of the points could make a right angle
# for s in combinations(tree_coords, 4):
#     a = s[0]
#     b = s[1]
#     c = s[3]

#     absq = ((a[1]-b[1])**2)+((a[0]-b[0])**2)
#     bcsq = ((b[1]-c[1])**2)+((b[0]-c[0])**2)
#     acsq = ((a[1]-c[1])**2)+((a[0]-c[0])**2)

#     sq_sides = [absq, bcsq, acsq]
#     sq_sides.sort()

#     if sq_sides[0]+sq_sides[1] == sq_sides[2]:
#         possible_squares.append(s)

# print("Found", len(possible_squares), "quadrilaterals, checking which are squares...")
# actual_squares = []

# for s in possible_squares:
#     # check the length of each side. If they're all equal, then it's a square
#     each_side = list(combinations(s, 2))
#     #print(each_side)
#     distances = []
#     for l in each_side:
#         # Calculate the square of the distance between each set of coordinates
#         side_squares = ((l[1][0]-l[0][0])**2)+((l[1][1]-l[0][1])**2)
#         # Append it to the list of squared distances for this quadrilateral
#         distances.append(side_squares)
#     # sort the values so that the sides of the square all come first, diagonals are at the end
#     distances.sort()
#     ## check all direct side squares are equal
#     if (distances[0] == distances[1] and
#         distances[0] == distances[2] and
#         distances[0] == distances[3]):
#         ## check all diagonal squares are equal and diagonal squares are 2x straight side squares
#         if (distances[4] == distances[5] and
#             distances[4] == 2*distances[0]):
#             # then it's a square
#             actual_squares.append(s)

# print("Part 2 result:",len(actual_squares)," squares")


##### Part 2: part 2: diagonal pair hashing

## After consulting the internet, there's a thing called a diagonal-pair hashing method
# The idea being we only need to iterate over pairs coords which form opposite corners of a square
# We can then find the midpoint and rotate 90 degrees to find the other two corners
# If those two points both also appear in our list of trees, then we have a square.

# This returns fair fewer sets to iterate over
# With 1466 trees, that's 1073845 combinations, as opposed to billions.
unique_pairs = list(combinations(tree_coords, 2))
print("Number of pairs to evaluate:", len(unique_pairs))

# Initialise square counter
part_2_square_count = 0

# For each pair in our list...
for p in unique_pairs:
    # Find the midpoint between the two trees
    a = p[0]
    b = p[1]
    mx = (a[0]+b[0])/2
    my = (a[1]+b[1])/2

    # calculate the half diagonal vector
    # aka the distance from the midpoint to points c and d
    deltax = (b[0]-a[0])/2
    deltay = (b[1]-a[1])/2

    # rotate through 90 degrees to get the other two corners

    # point c
    cx = mx - deltay
    cy = my + deltax
    c = (cx,cy)

    # point d
    dx = mx + deltay
    dy = my - deltax
    d = (dx, dy)

    if c in tree_coords and d in tree_coords:
        ## if both points are also in our list, we have a square.
        part_2_square_count +=1

# Divide the final number by two to account for duplicate matches
print("Part 2 result: ",int(part_2_square_count/2), "squares")
