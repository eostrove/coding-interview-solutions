# Root-to-Leaf Route Finder (Backtracking, Easy)
# https://firecode.io/problems/py/root-to-leaf-route-finder?ref=gh
# Solved 2026-11-11

from typing import List, Optional
from TreeNode import TreeNode

class Solution:
    def binary_tree_paths(self, root: Optional[TreeNode]) -> List[str]:
        unique_routes = []
        curr_route = []
        # use dfs to traverse the tree
        def dfs(node):
            if not node:
                return
            curr_route.append(str(node.data))
            # we found a leaf
            if not node.left and not node.right:
                unique_routes.append("->".join(curr_route))
            else:
                dfs(node.left)
                dfs(node.right)
            curr_route.pop()
        dfs(root)
        return unique_routes
