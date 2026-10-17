# Distinct Non-Collinear Trio (Math, Easy)
# https://firecode.io/problems/py/distinct-non-collinear-trio?ref=gh
# Solved 2026-10-17

from typing import List

class Solution:
    def is_boomerang(self, points: List[List[int]]) -> bool:
        # figure out slope between point 1 and 2
        point1, point2, point3 = points
        if point1 == point2 or point2 == point3 or point3 == point1:
            return False
        slope = [point2[0]-point1[0], point2[1]-point1[1]]
        # predict where 3rd point in line would be
        in_line_point3 = [point2[0]+slope[0],point2[1]+slope[1]]
        print(in_line_point3)
        # if that 3rd point doesn't line up with actual 3rd point return True
        return point3 != in_line_point3
