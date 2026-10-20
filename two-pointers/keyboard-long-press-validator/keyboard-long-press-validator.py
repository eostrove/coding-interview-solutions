# Keyboard Long Press Validator (Two pointers, Easy)
# https://firecode.io/problems/py/keyboard-long-press-validator?ref=gh
# Solved 2026-10-20

class Solution:
    def is_long_pressed_name(self, name: str, typed: str) -> bool:
        # get count of typed chars
        # go through name and check that there are enough chars
        char_count = {}
        for char in typed:
            char_count[char] = char_count.get(char, 0) + 1

        for char in name:
            if not char in char_count or char_count[char] == 0:
                return False
            else:
                char_count[char] -= 1
        return True
