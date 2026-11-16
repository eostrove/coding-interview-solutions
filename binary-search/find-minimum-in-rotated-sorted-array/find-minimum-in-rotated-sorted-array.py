# Find Minimum in Rotated Sorted Array (Binary search, Medium)
# https://firecode.io/problems/py/find-minimum-in-rotated-sorted-array?ref=gh
# Solved 2026-11-16

from typing import List

class Solution:
    def find_min(self, nums: List[int]) -> int:
        # think this is a binary search
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            # the minimum value is between m and r
            if nums[m] > nums[r]:
                l = m + 1
            # the minimum value is between l and m
            elif nums[m] < nums[r]:
                r = m
        return nums[l]

# [3,1,2]
#  l m r
#
