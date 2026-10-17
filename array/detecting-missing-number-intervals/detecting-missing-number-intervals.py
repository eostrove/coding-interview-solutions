# Detecting Missing Number Intervals (Array, Easy)
# https://firecode.io/problems/py/detecting-missing-number-intervals?ref=gh
# Solved 2026-10-17

from typing import List

class Solution:
    def find_missing_ranges(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:
        if not len(nums):
            return [[lower, upper]]

        res = []
        # handle edge case where lower is less than nums start
        if lower < nums[0]:
            res.append([lower, nums[0]-1])
        
        # go through all points
        prev = lower
        for i in range(len(nums)):
            num = nums[i]
            if i > 0 and nums[i]-1 != prev and prev + 1 < num:
                res.append([prev+1, num - 1])
            prev = num

        # handle edge case where upper is greater than nums end
        if nums[-1] < upper:
            res.append([nums[-1]+1, upper])
        
        return res

# try it out
# [0,1,3,50,75]
#      i
# prev = 1
# res = []
