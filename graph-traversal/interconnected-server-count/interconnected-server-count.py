# Interconnected Server Count (Graph traversal, Easy)
# https://firecode.io/problems/py/interconnected-server-count?ref=gh
# Solved 2026-10-20

from typing import List

class Solution:
    def count_servers(self, grid: List[List[int]]) -> int:
        count = {}
        # go through every point in grid
        for y in range(len(grid)):
            for x in range(len(grid)):
                if grid[y][x] == 0:
                    continue
                # use a dict to store count of servers in each row or column
                if f"row-{y}" not in count:
                    count[f"row-{y}"] = []
                if f"col-{x}" not in count:
                    count[f"col-{x}"] = []
                count[f"row-{y}"].append(f"{x}-{y}")
                count[f"col-{x}"].append(f"{x}-{y}")
        
        # then get the values of the dict where length >= 2.
        matches = []
        for key, values in count.items():
            print(key, values)
            if len(values) >= 2:
                for value in values:
                    matches.append(value)
        # create a set of those values (we don't want duplicate points)
        unique_matches = set(matches)
        # return the size of the set
        return len(unique_matches)
