# Duplicate and Missing Number Finder (Bit manipulation, Easy)
# https://firecode.io/problems/py/duplicate-and-missing-number-finder?ref=gh
# Solved 2026-09-28

from typing import List

class Solution:
    def find_error_nums(self, nums: List[int]) -> List[int]:
        # thinking of a few ways to do this
        # 1. go through each num in nums and add it to a set
        #    if it already exists in the set, save it as duplicate
        #    then go through for i in range(len(nums): and check if set has num
        #    if it doesn't, we know this is the missing num
        #    we go through nums twice and store 2 variables
        # 2. sort nums and use 2 pointer. if nums[l] == nums[r] we found a duplicate
        #    if nums[l] + 1 = nums[r] we found the missing value -> nums[l] + 1 = missing
        #    this is 2N time complexity bc I go through N once to sort and again with my pointers
        #    I use 2 variables to store dupe and missing. But this is less space than solution 1 bc I don't make a new set
        nums.sort()
        
        dupe, missing = None, None
        if nums[0] != 1:
            missing = 1
        elif nums[-1] != len(nums):
            missing = len(nums)
        for i in range(1, len(nums)):
            # we found a dupe
            if nums[i-1] == nums[i]:
                dupe = nums[i]
            elif nums[i-1] + 2 == nums[i]:
                missing = nums[i-1] + 1
        return [dupe, missing]
