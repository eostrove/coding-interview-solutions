# Consecutive Rising Digits (Simulation, Easy)
# https://firecode.io/problems/py/consecutive-rising-digits?ref=gh
# Solved 2026-11-16

from typing import List

class Solution:
    def sequential_digits(self, low: int, high: int) -> List[int]:
        
        res = []
        for start in range(1, 10):
            num = start
            while num <= high and num % 10 < 9:
                num = num * 10 + (num % 10 + 1)
                if low <= num <= high:
                    res.append(num)
        res.sort()
        return res
