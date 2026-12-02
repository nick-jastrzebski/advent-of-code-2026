"""Advent of Code Day 1 Challenge"""

import pandas as pd
import pandasql as ps

with open("day-1/input",
          mode="r",
          encoding="utf-8"
          ) as f:
    content = f.read().splitlines()

    df = pd.DataFrame(
        data=content,
        columns=["id"]
        )

part_1_result = ps.sqldf(
    "select id, COUNT(id) as count from df group by id order by count desc limit 3"
    )
part_1_answer = (
    int(part_1_result['id'].iloc[0]) *
    int(part_1_result['id'].iloc[1]) *
    int(part_1_result['id'].iloc[2])
    )
print("Part 1 result:", part_1_answer)

part_2_result = ps.sqldf(
    "select id, COUNT(id) as count from df group by id order by count asc limit 3"
    )
part_2_answer = (
    int(part_2_result['id'].iloc[0]) *
    int(part_2_result['id'].iloc[1]) *
    int(part_2_result['id'].iloc[2])
    )
print("Part 2 result:", part_2_answer)
