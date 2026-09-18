# Merge sorted arrays (Sorting, Easy)
# https://firecode.io/problems/py/merge-sorted-arrays?ref=gh
# Solved 2026-09-18

from typing import List

class Solution:
    def merge_sorted(self, arr1: List[int], arr2: List[int]) -> List[int]:
        new_array = []
        i, j = 0, 0
        while i < len(arr1) and j < len(arr2):
            if arr1[i] <= arr2[j]:
                new_array.append(arr1[i])
                i += 1
            else:
                new_array.append(arr2[j])
                j += 1
        while i < len(arr1):
            new_array.append(arr1[i])
            i += 1
        while j < len(arr2):
            new_array.append(arr2[j])
            j += 1
        return new_array
