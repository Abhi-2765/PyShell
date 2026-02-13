#commands.py

from dataclasses import dataclass
from typing import Optional, List

BUILTINS = ["exit", "echo", "type", "pwd", "cd"]

@dataclass
class Command:
    name: str
    args: List[str]

    stdout_file: Optional[str] = None
    stdout_mode: str = "w"

    stderr_file: Optional[str] = None
    stderr_mode: str = "w"


class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEndOfWord = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str):
        node = self.root
        for char in word:
            index = ord(char) - ord("a")
            if node.children[index] is None:
                node.children[index] = TrieNode()
            node = node.children[index]
        node.isEndOfWord = True

    def _collect_words(self, node, prefix, results):
        if node.isEndOfWord:
            results.append(prefix)

        for i in range(26):
            child = node.children[i]
            if child is not None:
                self._collect_words(child, prefix + chr(i + ord("a")), results)

    def completions(self, prefix: str):
        node = self.root

        for char in prefix:
            index = ord(char) - ord("a")
            if node.children[index] is None:
                return []
            node = node.children[index]

        results = []
        self._collect_words(node, prefix, results)
        return results


trie = Trie()
for word in BUILTINS:
    trie.insert(word)


def completer(text, state):
    matches = trie.completions(text)
    if state < len(matches):
        return matches[state] + " "
    return None
