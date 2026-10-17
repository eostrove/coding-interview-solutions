# Array-Encoded Integer Sum (Math, Easy)
# https://firecode.io/problems/py/array-encoded-integer-sum?ref=gh
# Solved 2026-10-17

from typing import List

class Solution:
    def add_to_array_form(self, arr: List[int], k: int) -> List[int]:
        l = 0
        for i in range(len(arr)):
            n = arr[i] * (10 ** (len(arr)-1-i))
            l += n
        total = k + l
        return [int(x) for x in str(total)]

# test it out
# arr = [1,2,0,0]
# l = 0
# i = 0
# n = 1 * (10 ** (4-1-0))
