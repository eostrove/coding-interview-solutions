# Compute the Maximum Element in Derived Array (Simulation, Easy)
# https://firecode.io/problems/py/compute-the-maximum-element-in-derived-array?ref=gh
# Solved 2026-09-23

class Solution:
    def get_maximum_generated(self, n: int) -> int:
        if n == 0:
            return 0
        nums = [0] * (n + 1)
        nums[1] = 1
        for i in range(1, len(nums)):
            if 2 <= 2 * i <= n:
                nums[2 * i] = nums[i]
            if 2 <= 2 * i + 1 <= n:
                nums[2 * i + 1] = nums[i] + nums[i + 1]
        return max(nums)
        
        # lets test this out
        # n = 7
        # nums = [0,1,1,0,1,0,0,0]
        #             i
        # 2 <= 2 * i <= n /// 2 <= 2*2 <= 7
