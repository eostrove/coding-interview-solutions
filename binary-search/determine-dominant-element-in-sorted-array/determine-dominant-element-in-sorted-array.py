# Determine Dominant Element in Sorted Array (Binary search, Easy)
# https://firecode.io/problems/py/determine-dominant-element-in-sorted-array?ref=gh
# Solved 2026-11-16

from typing import List
from bisect import bisect_left, bisect_right

class Solution:
    def is_majority_element(self, arr: List[int], target: int) -> bool:
        count = 0
        for num in arr:
            if num == target:
                count += 1
        return True if count > len(arr) / 2 else False
