# Most Frequent Non-Banned Word (Hash map, Easy)
# https://firecode.io/problems/py/most-frequent-non-banned-word?ref=gh
# Solved 2026-11-10

from typing import List
import string

class Solution:
    def most_common_word(self, paragraph: str, banned: List[str]) -> str:
        banned_words = set(banned)

       
        p_no_punctuation = ''.join([char for char in paragraph if char not in string.punctuation])
        words = p_no_punctuation.split(" ")
        print(words)
        
        word_counts = {}
        for w in words:
            word = w.lower()
            if word in word_counts:
                word_counts[word] += 1
            elif word not in banned_words:
                word_counts[word] = 1

        return max(word_counts, key=word_counts.get)
