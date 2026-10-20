# Count the leaves of a binary tree (Recursion, Easy)
# https://firecode.io/problems/py/count-the-leaves-of-a-binary-tree?ref=gh
# Solved 2026-10-20

from TreeNode import TreeNode

class Solution:
    def num_leaves(self, root: TreeNode) -> int:
        
        def dfs(node):
            if not node:
                return 0
            if not node.left and not node.right:
                return 1
            left = dfs(node.left)
            right = dfs(node.right)
            return left + right
        return dfs(root)
