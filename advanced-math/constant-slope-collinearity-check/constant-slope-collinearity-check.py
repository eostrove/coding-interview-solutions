# Constant Slope Collinearity Check (Advanced math, Easy)
# https://firecode.io/problems/py/constant-slope-collinearity-check?ref=gh
# Solved 2026-11-09

from typing import List

class Solution:
    def check_straight_line(self, coordinates: List[List[int]]) -> bool:
        # if the points are in one straight line,
        # we should be able to take the slope from points at index 0 and 1
        # to get a slope. We should be able to use that slope to get every point in the list
        if len(coordinates) == 2:
            return True
        # slope = x / y
        delta_x = coordinates[1][0] - coordinates[0][0]
        delta_y = coordinates[1][1] - coordinates[0][1]
        first = coordinates[0]
        for i in range(2, len(coordinates)):
            curr = coordinates[i]
            if delta_x * (curr[1] - first[1]) != delta_y * (curr[0] - first[0]):
                return False
        return True
