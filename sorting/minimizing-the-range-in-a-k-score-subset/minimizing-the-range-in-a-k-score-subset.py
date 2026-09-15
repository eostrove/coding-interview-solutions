# Minimizing the Range in a k-Score Subset (Sorting, Easy)
# https://firecode.io/problems/py/minimizing-the-range-in-a-k-score-subset?ref=gh
# Solved 2026-09-15

from typing import List

class Solution:
    def minimum_difference(self, nums: List[int], k: int) -> int:
        # sort the scores
        # go through the scores with 2 pointers that are a distance of k apart
        # save the min_score_gap
        nums.sort()
        min_score_gap = nums[-1] - nums[0]
        for i in range(k-1, len(nums)):
            score_gap = nums[i] - nums[i-k+1]
            min_score_gap = min(min_score_gap, score_gap)
        return min_score_gap
