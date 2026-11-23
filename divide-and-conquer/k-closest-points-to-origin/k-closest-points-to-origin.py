# K Closest Points to Origin (Divide and conquer, Medium)
# https://firecode.io/problems/py/k-closest-points-to-origin?ref=gh
# Solved 2026-11-23

from typing import List
from collections import deque
import math

class Solution:
    def k_closest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # 1. use a stack to store [point, distance]
        stack = []
        # 2. add the first k points & their distance to the stack
        for i in range(k):
            x, y = points[i]
            distance = math.sqrt((x * x) + (y * y))
            stack.append([[x, y], distance])
        
        # 3. sort the stack of length k by distance
        stack = deque(sorted(stack, key=lambda x: -x[1]))
        # 4. if new point distance < stack[0] distance,
        # leftpop off the stack and add the new point
        for i in range(k, len(points)):
            x, y = points[i]
            distance = math.sqrt((x * x ) + (y * y))
            if distance < stack[0][1]:
                stack.popleft()
                stack.append([[x, y], distance])
        
        return [p[0] for p in stack]
