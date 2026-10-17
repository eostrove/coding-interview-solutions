# Happy numbers (Simulation, Easy)
# https://firecode.io/problems/py/happy-numbers?ref=gh
# Solved 2026-10-17

class Solution:
    def is_happy(self, n: int) -> bool:

        seen = set()
        def calculate(n:int):
            if n == 1:
                return True
            if n in seen:
                return False
            seen.add(n)
            # otherwise split num
            nums = [int(x) for x in str(n)]
            total = sum([x ** 2 for x in nums])
            return calculate(total)
        return calculate(n)
