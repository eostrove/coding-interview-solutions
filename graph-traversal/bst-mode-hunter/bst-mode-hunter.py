# BST Mode Hunter (Graph traversal, Medium)
# https://firecode.io/problems/py/bst-mode-hunter?ref=gh
# Solved 2026-10-21

from typing import List, Optional
from TreeNode import TreeNode

class Solution:
    def find_mode(self, root: Optional[TreeNode]) -> List[int]:
        
        val_count = {}

        def dfs(node):
            nonlocal val_count
            if not node:
                return
            if node.data not in val_count:
                val_count[node.data] = 1
            else:
                val_count[node.data] += 1
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        res, max_freq = [], 1
        for key, value in val_count.items():
            if value > max_freq:
                max_freq = value
                res = [key]
            elif value == max_freq:
                res.append(key)
        # now get key with max count out of val_count
        return res
