# Count Array Elements Between Extremes (Sorting, Easy)
# https://firecode.io/problems/py/count-array-elements-between-extremes?ref=gh
# Solved 2026-11-12

from typing import List

class Solution:
    def count_elements(self, nums: List[int]) -> int:
        min_val = min(nums)
        max_val = max(nums)
        return len([num for num in nums if min_val < num < max_val])
