# Genuine Overlap Detection for Axis-Aligned Rectangles (Advanced math, Easy)
# https://firecode.io/problems/py/genuine-overlap-detection-for-axis-aligned-rectangles?ref=gh
# Solved 2026-10-20

from typing import List

class Solution:
    def is_rectangle_overlap(self, rec1: List[int], rec2: List[int]) -> bool:
        # a rectangle overlaps if the interior point of one rectangle 
        # overlaps with the other rectangle

        # get the interior points of rec1
        rec1_interior = set()
        for x in range(rec1[0]+1, rec1[2]):
            for y in range(rec1[1]+1, rec1[3]):
                rec1_interior.add(f"{x}-{y}")
        
        # now check if ANY point in rec2 exists in rec1_interior
        for x in range(rec2[0], rec2[2]+1):
            for y in range(rec2[1], rec2[3]+1):
                if f"{x}-{y}" in rec1_interior:
                    return True
        return False
