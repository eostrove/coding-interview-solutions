# Product of Array Except Self (Prefix sum, Medium)
# https://firecode.io/problems/py/product-of-array-except-self?ref=gh
# Solved 2026-10-21

from typing import List

class Solution:
    def product_except_self(self, nums: List[int]) -> List[int]:
        # build an array of product of values left of i
        left = [1] * len(nums)
        prod = 1
        for i in range(1, len(nums)):
            prod *= nums[i-1]
            left[i] = prod
        # left = [1,1,2,6]
        # build an array of product of values after i
        right = [1] * len(nums)
        prod = 1
        for i in range(len(nums)-2, -1, -1):
            prod *= nums[i+1]
            right[i] = prod
        print("l", left)
        print("r: ", right)
        # right [24,12,4,1]
        # use before and after to build res array
        res = [1] * len(nums)
        for i in range(len(nums)):
            res[i] = left[i] * right[i]
        return res
