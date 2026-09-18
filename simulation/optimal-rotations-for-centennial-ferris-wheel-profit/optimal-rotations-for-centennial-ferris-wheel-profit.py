# Optimal Rotations for Centennial Ferris Wheel Profit (Simulation, Easy)
# https://firecode.io/problems/py/optimal-rotations-for-centennial-ferris-wheel-profit?ref=gh
# Solved 2026-09-18

from typing import List

class Solution:
    def min_operations_max_profit(self, customers: List[int], boarding_cost: int, running_cost: int) -> int:
        max_profit = [0, -1] # [profit, # rotations]
        boarded, waiting, rotation = 0, 0, 1
        
        def calculate_profit(c: int):
            nonlocal waiting, boarded, rotation, max_profit
        
            boarding = 4 if c + waiting >= 4 else c + waiting
            boarded += boarding
            waiting += c - boarding
            # determine the profit of them boarding
            profit = (boarded * boarding_cost) - (running_cost * rotation)
            if profit > max_profit[0]:
                max_profit = [profit, rotation]
            rotation += 1

        for c in customers:
            calculate_profit(c)
        while waiting > 0:
            calculate_profit(0)
        
        return max_profit[1]
            
        
        # [0,10,0,0,5,2] | 4 
        # max_profit = [0, 1]
        # [0,10,0,0,5,2]
        #     c
        # c        = 10
        # boarding = 4
        # boarded  = 4
        # waiting  = 6
        # rotation = 1
        # profit   = ( * 4) - ( * 6) = 3 - 92
