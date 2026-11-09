# Rotate Image (Math, Medium)
# https://firecode.io/problems/py/rotate-image?ref=gh
# Solved 2026-11-09

from typing import List

class Solution:
    def rotate(self, matrix: List[List[int]]) -> List[List[int]]:
        
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for i in range(n):
            for j in range(n // 2):
                matrix[i][j], matrix[i][n - 1 - j] = matrix[i][n - 1 - j], matrix[i][j]
        return matrix
