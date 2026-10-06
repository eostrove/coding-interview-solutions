# Bipartite Graph Partition Validator (Graph traversal, Medium)
# https://firecode.io/problems/py/bipartite-graph-partition-validator?ref=gh
# Solved 2026-10-06

from typing import List
from collections import deque

class Solution:
    def is_bipartite(self, graph: List[List[int]]) -> bool:
        if not graph: return True
        # use dict to store visited node values and their assigned colors
        visited = {}
        def dfs(node: int, color: str):
            if node in visited and visited[node] != color:
                return False
            if node in visited:
                # we don't need to re-calculate this node
                return True
            # assign a color (team) to this node if we haven't visited it before
            visited[node] = color
            neighbors = graph[node]
            for neighbor in neighbors:
                valid_neighbor = dfs(neighbor, "green" if color == "red" else "red")
                if not valid_neighbor: return False
            return True
        return dfs(0, "green")
