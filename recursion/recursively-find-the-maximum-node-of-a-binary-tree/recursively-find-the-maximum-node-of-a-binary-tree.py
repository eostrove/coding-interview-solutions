# Recursively find the maximum node of a binary tree (Recursion, Easy)
# https://firecode.io/problems/py/recursively-find-the-maximum-node-of-a-binary-tree?ref=gh
# Solved 2026-10-17

import sys

from TreeNode import TreeNode

class Solution:
    def max_data(self, root: TreeNode) -> int:
        
        def dfs(max_val:int, node: TreeNode):
            if not node:
                return max_val
            max_val = node.data if max_val < node.data else max_val
            left_max = left = dfs(max_val, node.left)
            right_max = left = dfs(max_val, node.right)
            return max(max_val, left_max, right_max)
        
        return dfs(float("-Inf"), root)
