# Linked List Component Clusters (Linked list, Easy)
# https://firecode.io/problems/py/linked-list-component-clusters?ref=gh
# Solved 2026-11-23

from typing import Optional, List
from ListNode import ListNode

class Solution:
    def num_components(self, head: Optional[ListNode], nums: List[int]) -> int:
        s = set(nums)
        curr = head
        components = 0
        segment_found = False

        while curr:
            if curr.data in s:
                segment_found = True
            else:
                if segment_found:
                    components += 1
                    segment_found = False
            curr = curr.next
        
        if segment_found:
            components += 1
        return components

# head = [0,1,2,3]
#.            c
# s = [0,1,3]
# s_f = False
# components = 1
