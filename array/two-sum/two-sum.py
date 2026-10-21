# Two Sum (Array, Easy)
# https://firecode.io/problems/py/two-sum?ref=gh
# Solved 2026-10-21

from typing import List

class Solution:
    def two_sum(self, arr: List[int], target: int) -> List[int]:
        dict = {}
        for i, num in enumerate(arr):
            needed_num = target - num if (target < 0 and num < 0) or (target > 0 and num > 0) else abs(target - num)
            if needed_num in dict:
                return [dict[needed_num], i]
            else:
                dict[num] = i
            print(dict)
        return []

# [1,9,3,4,5], target = 10
# dict
