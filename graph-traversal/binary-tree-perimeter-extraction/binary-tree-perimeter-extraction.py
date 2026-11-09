# Binary Tree Perimeter Extraction (Graph traversal, Medium)
# https://firecode.io/problems/py/binary-tree-perimeter-extraction?ref=gh
# Solved 2026-11-09

from typing import Optional, List
from TreeNode import TreeNode

class Solution:
    def boundary_of_binary_tree(self, root: Optional[TreeNode]) -> List[int]:
        if not root.left and not root.right:
            return [root.data]
        # get left boundary
        left = []
        def get_left(node):
            if not node or (not node.left and not node.right):
                return
            left.append(node.data)
            if node.left:
                get_left(node.left)
            elif node.right:
                get_left(node.right)
        get_left(root.left)

        # get right boundary
        right = []
        def get_right(node):
            if not node or (not node.left and not node.right):
                return
            if node.right:
                get_right(node.right)
            elif node.left:
                get_right(node.left)
            right.append(node.data)
        get_right(root.right)

        # get leaves
        leaves = []
        def get_leaves(node):
            if not node:
                return
            if not node.left and not node.right:
                leaves.append(node.data)
            get_leaves(node.left)
            get_leaves(node.right)
        get_leaves(root)

        return [root.data] + left + leaves + right
