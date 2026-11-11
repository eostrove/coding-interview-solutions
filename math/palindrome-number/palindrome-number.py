# Palindrome Number (Math, Easy)
# https://firecode.io/problems/py/palindrome-number?ref=gh
# Solved 2026-11-11

class Solution:
    def is_palindrome(self, input_int: int) -> bool:
        # 1. convert number to string
        n = str(input_int)
        # 2. use two pointers from front and back. make sure values are the same
        l, r = 0, len(n) - 1
        while l <= r:
            if n[l] != n[r]:
                return False
            l += 1
            r -= 1
        return True
