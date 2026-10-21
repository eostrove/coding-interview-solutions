# Iteratively find a node in a binary tree (Binary tree, Easy)
# https://firecode.io/problems/py/iteratively-find-a-node-in-a-binary-tree?ref=gh
# Solved 2026-10-21

from collections import deque
from TreeNode import TreeNode

class Solution:
    def find_node(self, root: TreeNode, n: int) -> bool:
        if not root:
            return False
        if root.data == n:
            return True
        left = self.find_node(root.left, n)
        right = self.find_node(root.right, n)
        return left or right
