# Common Elements with Minimum Combined Index Sum (Hash map, Easy)
# https://firecode.io/problems/py/common-elements-with-minimum-combined-index-sum?ref=gh
# Solved 2026-10-17

from typing import List

class Solution:
    def find_restaurant(self, list1: List[str], list2: List[str]) -> List[str]:
        # 1. go through list1 and save the word and index in a dict
        words = {}
        for i, word in enumerate(list1):
            words[word] = i

        min_index_sum = len(list1) + len(list2)
        res = []
        # 2. go thorugh list2 and if it exists in our dict, get the index values
        for i, word in enumerate(list2):
            if word in words:
                index_sum = i + words[word]
                # 3. if this is the min index sum, update res
                if index_sum < min_index_sum:
                    res = [word]
                    min_index_sum = index_sum
                elif index_sum == min_index_sum:
                    res.append(word)
        return res
