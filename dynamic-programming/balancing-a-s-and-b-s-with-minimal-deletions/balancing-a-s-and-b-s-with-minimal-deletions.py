# Balancing a's and b's with Minimal Deletions (Dynamic programming, Medium)
# https://firecode.io/problems/py/balancing-a-s-and-b-s-with-minimal-deletions?ref=gh
# Solved 2026-11-16

class Solution:
    def minimum_deletions(self, s: str) -> int:
        # we are looking for instances where b comes before a
        # and determining if it makes more sense to delete the As or Bs
        # count A's and B's
        b, deletions = 0, 0
        for char in s:
            if char == "a":
                # if we have B's before the A, evaluate if it's cheaper to delete B or A
                if b > 0:
                    deletions = min(deletions + 1, b)
            else:
                b += 1
        return deletions

# "aababbab"
#        i
# a = 3
# b = 3
# del = 1
