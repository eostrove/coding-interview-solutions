# Optimal Deci-Binary Decomposition (Greedy, Easy)
# https://firecode.io/problems/py/optimal-deci-binary-decomposition?ref=gh
# Solved 2026-10-17

class Solution:
    def min_partitions(self, n: str) -> int:
        # we know how many binary digits we need based on the max int in the number
        nums = [int(x) for x in n]
        return max(nums)
