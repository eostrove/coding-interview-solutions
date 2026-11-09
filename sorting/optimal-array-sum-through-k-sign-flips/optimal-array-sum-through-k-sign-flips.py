# Optimal Array Sum Through K Sign Flips (Sorting, Easy)
# https://firecode.io/problems/py/optimal-array-sum-through-k-sign-flips?ref=gh
# Solved 2026-11-09

from typing import List

class Solution:
    def largest_sum_after_k_negations(self, nums: List[int], k: int) -> int:
        # 1. sort nums
        nums.sort()
        remaining_flips = k
        # 2. flip all negative numbers
        i = 0
        while i < len(nums) and nums[i] < 0 and remaining_flips > 0:
            nums[i] = -nums[i] 
            remaining_flips -= 1
            i += 1
        if remaining_flips:
            # 3. flip the smallest number the N flips that remain
            nums.sort()
            if remaining_flips % 2 > 0:
                nums[0] = - nums[0]
        return sum(nums)
