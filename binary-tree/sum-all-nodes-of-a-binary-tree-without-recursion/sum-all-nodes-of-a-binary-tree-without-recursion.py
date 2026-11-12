# Sum all nodes of a binary tree without recursion (Binary tree, Easy)
# https://firecode.io/problems/py/sum-all-nodes-of-a-binary-tree-without-recursion?ref=gh
# Solved 2026-11-12

from collections import deque

from TreeNode import TreeNode

class Solution:
    def sum_nodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        # use bfs
        values = []
        queue = deque([root])
        while queue:
            curr = queue.popleft()
            values.append(curr.data)
            if curr.left:
                queue.append(curr.left)
            if curr.right:
                queue.append(curr.right)
        return sum(values)
