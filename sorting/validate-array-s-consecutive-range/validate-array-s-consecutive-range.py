# Validate Array's Consecutive Range (Sorting, Easy)
# https://firecode.io/problems/py/validate-array-s-consecutive-range?ref=gh
# Solved 2026-10-17

from typing import List

class Solution:
    def is_consecutive(self, arr: List[int]) -> bool:
        arr.sort()
        for i in range(1, len(arr)):
            if arr[i-1] + 1 < arr[i] or arr[i-1] == arr[i]:
                return False
        return True
        # options
        # 1. I could sort the array for 1N and then check every value
        # starting at the min and make sure it increemnts by 1
        # 2. I could create a set of the expected valeus
