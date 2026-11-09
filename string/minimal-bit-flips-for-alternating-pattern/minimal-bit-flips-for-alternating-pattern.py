# Minimal Bit Flips for Alternating Pattern (String, Easy)
# https://firecode.io/problems/py/minimal-bit-flips-for-alternating-pattern?ref=gh
# Solved 2026-11-09

class Solution:
    def min_operations(self, s: str) -> int:
        start_0_flips, start_1_flips = 0, 0
        for i, char in enumerate(s):
            if (i % 2 == 0 and char == "0") or (i % 2 == 1 and char == "1"):
                start_1_flips += 1
            elif (i % 2 == 0 and char == "1") or (i % 2 == 1 and char == "0"):
                start_0_flips += 1
        return min(start_0_flips, start_1_flips)
