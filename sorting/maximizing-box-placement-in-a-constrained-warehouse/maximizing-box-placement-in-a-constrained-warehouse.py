# Maximizing Box Placement in a Constrained Warehouse (Sorting, Medium)
# https://firecode.io/problems/py/maximizing-box-placement-in-a-constrained-warehouse?ref=gh
# Solved 2026-11-17

from typing import List

class Solution:
    def max_boxes_in_warehouse(self, boxes: List[int], warehouse: List[int]) -> int:
        # array to store warehouse availability
        # array to store warehouse max access

        left_heights = [0] * len(warehouse)
        # get left side min height
        left_side_min = float('inf')
        for i, h in enumerate(warehouse):
            left_heights[i] = left_side_min
            left_side_min = min(left_side_min, h)
        
        # get right side min height
        right_heights = [0] * len(warehouse)
        right_side_min = float('inf')
        for i in range(len(warehouse) - 1, 0, -1):
            right_heights[i] = right_side_min
            right_side_min = min(right_side_min, h)
        print("left: ", left_heights)
        print("right: ", right_heights)
        # get the capacity of each room
        capacities = []
        for i, h in enumerate(warehouse):
            left_access = left_heights[i]
            right_access = right_heights[i]
            best_path = max(left_access, right_access)
            capacities.append(min(best_path, h))
        # sort the boxes array
        boxes.sort()
        capacities.sort()

        c, b, boxes_stored = 0, 0, 0
        print(capacities)
        print(boxes)
        while c < len(capacities) and b < len(boxes):
            if boxes[b] <= capacities[c]:
                boxes_stored += 1
                b += 1
            c += 1
        return boxes_stored
