# Lemonade Stand Cashier (Greedy, Easy)
# https://firecode.io/problems/py/lemonade-stand-cashier?ref=gh
# Solved 2026-11-09

from typing import List

class Solution:
    def lemonade_change(self, bills: List[int]) -> bool:
        # bank is an array where index 0 is 5's, 1 is 10's, 2 is 20's
        bank = [0] * 3
        for bill in bills:
            change = 0
            if bill == 5:
                bank[0] += 1
            elif bill == 10:
                bank[1] += 1
                change = 5
            else:
                bank[2] += 1
                change = 15
            while change > 0:
                if change >= 10 and bank[1] > 0:
                    change -= 10
                    bank[1] -= 1
                elif change >= 5 and bank[0] > 0:
                    change -= 5
                    bank[0] -= 1
                else:
                    return False
        return True
