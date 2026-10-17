# Optimal Array Augmentation to Meet Target Sum (Greedy, Easy)
# https://firecode.io/problems/py/optimal-array-augmentation-to-meet-target-sum?ref=gh
# Solved 2026-10-17

from typing import List

class Solution:
    def min_elements(self, arr: List[int], limit: int, goal: int) -> int:
        # 1. get sum of arr
        total = sum(arr)
        # 2. figure out how many times we need to add or subtract limit
        # to get to the goal
        delta = abs(goal) + abs(total) if (goal < 0 and total > 0) or (goal > 0 and total < 0) else abs(goal - total)
        return delta // limit if delta % limit == 0 else (delta // limit) + 1
