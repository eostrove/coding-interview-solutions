# Consecutive Subarray Repetition Detector (Simulation, Easy)
# https://firecode.io/problems/py/consecutive-subarray-repetition-detector?ref=gh
# Solved 2026-09-21

from typing import List

class Solution:
    def contains_pattern(self, arr: List[int], m: int, k: int) -> bool:
        pattern_count = 0
        for i in range(0, len(arr) - m):
            pattern_arr = arr[i:i+m]
            for j in range(i+m, len(arr), m):
                next_pattern = arr[j:j+m]
                if next_pattern != pattern_arr:
                    pattern_count = 0
                    break;
                pattern_count += 1
                if pattern_count == k - 1:
                    return True
        return False
        
        # arr = [1,2,4,4,4,4] m = 1, k = 3
        # i          i
        #                j
        # i = 2
        # j = 4
        # pattern_count = 1
        # pattern_arr   = [4]
        # next_pattern  = [4]
