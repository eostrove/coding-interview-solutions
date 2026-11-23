# Better recursive raise to power (Recursion, Easy)
# https://firecode.io/problems/py/better-recursive-raise-to-power?ref=gh
# Solved 2026-11-23

class Solution:
    def better_pow(self, base: float, exponent: int) -> float:
        if exponent < 0:
            if exponent == -1:
                return 1/base
            return (1/base) * self.better_pow(base, exponent + 1)
        else:
            if exponent == 1:
                return base
            return base * self.better_pow(base, exponent - 1)
