# One Swap to Equalize Strings (Hash map, Easy)
# https://firecode.io/problems/py/one-swap-to-equalize-strings?ref=gh
# Solved 2026-11-16

class Solution:
    def are_almost_equal(self, s1: str, s2: str) -> bool:
        if s1 == s2:
            return True
        if len(s1) != len(s2):
            return False
        
        first_diff_index, second_diff_index = None, None
        for i in range(len(s1)):
            if s1[i] != s2[i]:
                if first_diff_index == None:
                    first_diff_index = i
                elif second_diff_index == None:
                    second_diff_index = i
                    if s1[first_diff_index] != s2[second_diff_index] or s1[second_diff_index] != s2[first_diff_index]:
                        return False
                else:
                    return False
        return True
