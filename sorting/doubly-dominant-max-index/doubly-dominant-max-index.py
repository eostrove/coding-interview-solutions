# Doubly Dominant Max Index (Sorting, Easy)
# https://firecode.io/problems/py/doubly-dominant-max-index?ref=gh
# Solved 2026-10-18

from typing import List

class Solution:
    def dominant_index(self, nums: List[int]) -> int:
        # get the max value of the array
        highest_val = max(nums)
        # get the index of the max value
        highest_val_index = nums.index(highest_val)
        # sort the array
        nums.sort()
        # check if array[-2] * 2 <= array[-1]
        return highest_val_index if nums[-2] * 2 <= nums[-1] else -1
        # if so return the index from step 2. otherwise return -1
