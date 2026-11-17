# Progressive Candy Allocation (Simulation, Easy)
# https://firecode.io/problems/py/progressive-candy-allocation?ref=gh
# Solved 2026-11-17

from typing import List

class Solution:
    def distribute_candies(self, candies: int, num_people: int) -> List[int]:
        remaining_candies = candies
        res = [0] * num_people
        candy_increment, people_index = 1, 0
        while remaining_candies > 0:
            res[people_index] += candy_increment if candy_increment <= remaining_candies else remaining_candies
            remaining_candies -= candy_increment
            candy_increment += 1
            people_index = (people_index + 1) % num_people
        return res
