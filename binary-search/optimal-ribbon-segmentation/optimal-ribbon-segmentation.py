# Optimal Ribbon Segmentation (Binary search, Medium)
# https://firecode.io/problems/py/optimal-ribbon-segmentation?ref=gh
# Solved 2026-11-09

from typing import List

class Solution:
    def max_length(self, ribbons: List[int], k: int) -> int:
        # first sort ribbons
        ribbons.sort()
        # I want the max ribbon length. 
        # if it's impossible to get k ribbons return 0
        max_ribbon_length = 0
        l, r = 1, ribbons[-1]
        while l <= r:
            m = (l + r) // 2
            ribbons_of_size_m = 0
            for ribbon in ribbons:
                ribbons_of_size_m += ribbon // m
            print(ribbons_of_size_m, "ribbons of size m: ", m)
            if ribbons_of_size_m >= k:
                l = m + 1
                max_ribbon_length = max(max_ribbon_length, m)
            else:
                r = m - 1
        return max_ribbon_length
