# Single Element Removal for Ascending Order (Array, Easy)
# https://firecode.io/problems/py/single-element-removal-for-ascending-order?ref=gh
# Solved 2026-10-20

from typing import List

class Solution:
    def can_be_increasing(self, nums: List[int]) -> bool:
        # if nums is only 2 ints, we can always remove one char to make it increase
        if len(nums) <= 2:
            return True
        
        # now we know nums is at least 3 int's long
        # we will use 3 pointers
        one_char_removed = False
        for i in range(0, len(nums)-1):
            if i == 0:
                if nums[i] >= nums[i+1]:
                    one_char_removed = True
            else:
                left, mid, right = nums[i-1], nums[i], nums[i+1]
                if left <= mid and mid >= right:
                    if one_char_removed or left > right:
                        return False
                    else:
                        one_char_removed = True
        return True
        # if left < middle and middle > right we have an element to remove
        # but if left is ALSO > right then removing one elemnt is not enough

# try it out
# nums = [2,3,1,2]
#         l m r
# one_char_removed = False
