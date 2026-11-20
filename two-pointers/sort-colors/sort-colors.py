# Sort Colors (Two pointers, Medium)
# https://firecode.io/problems/py/sort-colors?ref=gh
# Solved 2026-11-20

from typing import List

class Solution:
    def sort_colors(self, nums: List[int]) -> List[int]:
        if len(nums) < 2:
            return nums
        red, white, blue = 0, 0, len(nums) - 1
        while white <= blue:
            # if middle value is red
            if nums[white] == 0:
                nums[red], nums[white] = nums[white], nums[red]
                red += 1
                white += 1
            elif nums[white] == 1:
                white += 1
            else:
                nums[white], nums[blue] = nums[blue], nums[white]
                blue -= 1

        return nums

# [0,1,2,0,1,2]
#.   l       r
