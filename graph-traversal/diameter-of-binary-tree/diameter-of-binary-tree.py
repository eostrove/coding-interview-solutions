# Diameter of Binary Tree (Graph traversal, Medium)
# https://firecode.io/problems/py/diameter-of-binary-tree?ref=gh
# Solved 2026-11-12

from typing import Optional
from TreeNode import TreeNode

class Solution:
    def diameter_of_binary_tree(self, root: Optional[TreeNode]) -> int:
        
        diameter = 0
        # use dfs and return the edges of each node
        def dfs(node):
            nonlocal diameter
            if not node:
                return 0
            left = dfs(node.left)
            right = dfs(node.right)
            diameter = max(diameter, left + right)
            return max(left, right) + 1
        dfs(root)
        return diameter
