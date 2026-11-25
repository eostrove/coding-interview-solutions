# Implement Trie (Prefix Tree) (Trie, Medium)
# https://firecode.io/problems/py/implement-trie-prefix-tree?ref=gh
# Solved 2026-11-25

from typing import List

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        for char in word:
            if char not in curr.children:
                curr.children[char] = TrieNode()
            curr = curr.children[char]
        curr.is_end = True

    def search(self, word: str) -> bool:
        curr = self.root
        for char in word:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return curr.is_end

    def starts_with(self, prefix: str) -> bool:
        curr = self.root
        for char in prefix:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return True

class Solution:
    def run_operations(self, operations: List[str], words: List[str]) -> List[str]:
        trie = Trie()
        results = []
        for operation, word in zip(operations, words):
            if operation == "insert":
                trie.insert(word)
            elif operation == "search":
                results.append("true" if trie.search(word) else "false")
            elif operation == "startsWith":
                results.append("true" if trie.starts_with(word) else "false")
        return results
