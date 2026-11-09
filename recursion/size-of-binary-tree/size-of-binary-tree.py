# Size of Binary Tree (Recursion, Easy)
# https://firecode.io/problems/py/size-of-binary-tree?ref=gh
# Solved 2026-11-09

from TreeNode import TreeNode

class Solution:
    def size(self, root: TreeNode) -> int:
        
        def dfs(node):
            if not node:
                return 0
            left = dfs(node.left)
            right = dfs(node.right)
            return 1 + left + right
        
        return dfs(root)
