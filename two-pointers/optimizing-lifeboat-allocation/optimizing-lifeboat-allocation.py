# Optimizing Lifeboat Allocation (Two pointers, Medium)
# https://firecode.io/problems/py/optimizing-lifeboat-allocation?ref=gh
# Solved 2026-10-17

from typing import List

class Solution:
    def num_rescue_boats(self, people: List[int], limit: int) -> int:
        people.sort()
        light, heavy = 0, len(people) - 1

        boats = 0
        while light <= heavy:
            boats += 1
            if people[heavy] + people[light] <= limit:
                light += 1
            heavy -= 1
        return boats

# test this out
# [1,2,2,3] limit = 3
#  l h
# boats = 2
