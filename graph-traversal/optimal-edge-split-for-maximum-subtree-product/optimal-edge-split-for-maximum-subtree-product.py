# Optimal Edge Split for Maximum Subtree Product (Graph traversal, Medium)
# https://firecode.io/problems/py/optimal-edge-split-for-maximum-subtree-product?ref=gh
# Solved 2026-11-09

from TreeNode import TreeNode
from typing import Optional

class Solution:
    def max_product(self, root: Optional[TreeNode]) -> int:
        # 1. do DFS to get the sum of each subtree
        # 2. use stored sums to get remainder tree = total tree sum - curr tree sum
        # 3. get the product

        sums = []
        def dfs_sums(node):
            if not node:
                return 0
            left = dfs_sums(node.left)
            right = dfs_sums(node.right)
            tree_sum = node.data + left + right
            sums.append(tree_sum)
            return tree_sum

        total_sum = dfs_sums(root)
        max_prod = 0

        for s in sums:
            remainder = total_sum - s
            product = s * remainder
            max_prod = max(max_prod, product)
        return max_prod
