# Mutate DNA pairs (Recursion, Easy)
# https://firecode.io/problems/py/mutate-dna-pairs?ref=gh
# Solved 2026-09-28

class Solution:
    def mutate_dna_pairs(self, sequence: str) -> str:
        if not len(sequence):
            return ""
        arr = []
        prev_char = None
        for char in sequence:
            if char == prev_char:
                arr.append("G")
            arr.append(char)
            prev_char = char
        return "".join(arr)
        
        # try it out
        # arr = ["T","G","T","G","T","G","T"]
        # seq = "TTTT"
        #           i
        # prev_char = "T"
