# Recursively delete the nth node of a linked list (Recursion, Easy)
# https://firecode.io/problems/py/recursively-delete-the-nth-node-of-a-linked-list?ref=gh
# Solved 2026-10-17

from ListNode import ListNode

class Solution:
    def delete_at_index(self, head: ListNode, n: int) -> ListNode:
        index = 0
        curr, prev = head, None
        # edge case if n == 0
        if n == 0:
            return curr.next
        while curr:
            if index == n:
                next_node = curr.next
                curr.next = None
                prev.next = next_node
                return head
            prev = curr
            curr = curr.next
            index += 1
        return head
