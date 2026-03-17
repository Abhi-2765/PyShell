import os
from .commands import BUILTINS


class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEndOfWord = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str):
        if not word:
            return

        node = self.root
        for char in word:
            # only allow a-z for now
            if not ("a" <= char <= "z"):
                return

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
            if not ("a" <= char <= "z"):
                return []

            index = ord(char) - ord("a")
            if node.children[index] is None:
                return []
            node = node.children[index]

        results = []
        self._collect_words(node, prefix, results)
        return results


def insert_path_executables(trie: Trie):
    path_env = os.environ.get("PATH", "")
    if not path_env:
        return

    for directory in path_env.split(os.pathsep):
        if not directory or not os.path.isdir(directory):
            continue

        try:
            for filename in os.listdir(directory):
                full_path = os.path.join(directory, filename)

                # must be a file and executable
                if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
                    trie.insert(filename)

        except PermissionError:
            continue


trie = Trie()

# Insert builtins
for word in BUILTINS:
    trie.insert(word)

# Insert executables from PATH
insert_path_executables(trie)


def completer(text, state):
    matches = trie.completions(text)
    if state < len(matches):
        return matches[state] + " "
    return None
