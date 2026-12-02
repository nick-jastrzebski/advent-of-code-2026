"""Advent of Code Day 1 Challenge"""

import os
import pandas as pd
import pandasql as ps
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


# Download the input data and import the values into a pandas dataframe
data = get_input_data(2026,1)
df = pd.DataFrame(
    data=data.splitlines(),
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
