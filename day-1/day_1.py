"""Advent of Code Day 1 Challenge"""

import pandas as pd
import pandasql as ps

# Read the input file and import the values into a pandas dataframe
with open("day-1/input",
          mode="r",
          encoding="utf-8"
          ) as f:
    content = f.read().splitlines()

    df = pd.DataFrame(
        data=content,
        columns=["id"]
        )

##### PART 1 #####

# Using pandasql, query the dataframe to group by id and get the count
# Sort the result by the count descending
# Keep only the top 3
part_1_result = ps.sqldf(
    "select id, COUNT(id) as count from df group by id order by count desc limit 3"
    )

# Multiply the three values together
part_1_answer = (
    int(part_1_result['id'].iloc[0]) *
    int(part_1_result['id'].iloc[1]) *
    int(part_1_result['id'].iloc[2])
    )

# Report answer
print("Part 1 result:", part_1_answer)

##### PART 2 #####

# Adjust the SQL query to flip the sort from descending to ascending
part_2_result = ps.sqldf(
    "select id, COUNT(id) as count from df group by id order by count asc limit 3"
    )

# Multiply the three values together
part_2_answer = (
    int(part_2_result['id'].iloc[0]) *
    int(part_2_result['id'].iloc[1]) *
    int(part_2_result['id'].iloc[2])
    )

# Report answer
print("Part 2 result:", part_2_answer)
