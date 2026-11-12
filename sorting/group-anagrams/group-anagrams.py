# Group Anagrams (Sorting, Easy)
# https://firecode.io/problems/py/group-anagrams?ref=gh
# Solved 2026-11-12

from typing import List
from collections import defaultdict

class Solution:
    def group_anagrams(self, strs: List[str]) -> List[List[str]]:
        # store dict of anagrams where key is letters & freq
        # i.e. a1e1t1 = ["eat", "tea", "ate"]
        anagrams = {}
        for word in strs:
            key = "".join(sorted(word))
            if key in anagrams:
                anagrams[key].append(word)
            else:
                anagrams[key] = [word]
        return list(anagrams.values())
