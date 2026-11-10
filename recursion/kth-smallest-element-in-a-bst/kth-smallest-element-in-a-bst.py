# Kth Smallest Element in a BST (Recursion, Medium)
# https://firecode.io/problems/py/kth-smallest-element-in-a-bst?ref=gh
# Solved 2026-11-10

from typing import List

from TreeNode import TreeNode

class Solution:
    def kth_smallest(self, root: TreeNode, k: int) -> int:
        # want to find the smallest value then bubble up

        vals = []
        def dfs(node):
            if not node:
                return 0
            dfs(node.left)
            vals.append(node.data)
            dfs(node.right)
        dfs(root)
        return vals[k-1]
