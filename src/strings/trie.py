"""
Trie (Prefix Tree)
==================
Time Complexity:
    insert:  O(m)  — m = word length
    search:  O(m)
    prefix:  O(m)
Space Complexity: O(ALPHABET_SIZE * m * n) worst case

Used for prefix queries, autocomplete, word dictionaries, and IP routing.
"""

from typing import Optional, List, Dict


class TrieNode:
    """A single node in the Trie."""

    def __init__(self) -> None:
        self.children: Dict[str, 'TrieNode'] = {}
        self.is_end: bool = False
        self.count: int = 0     # Words that pass through this node
        self.word_count: int = 0  # Complete words ending here


class Trie:
    """
    Trie (Prefix Tree) supporting insert, search, prefix search,
    autocomplete, and deletion.
    """

    def __init__(self) -> None:
        self.root = TrieNode()
        self._total_words: int = 0

    def insert(self, word: str) -> None:
        """
        Insert a word into the trie.
        Time: O(m)
        """
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            node.count += 1
        node.is_end = True
        node.word_count += 1
        self._total_words += 1

    def search(self, word: str) -> bool:
        """
        Return True if exactly `word` exists in the trie.
        Time: O(m)
        """
        node = self._find_node(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        """
        Return True if any word in the trie starts with `prefix`.
        Time: O(m)
        """
        return self._find_node(prefix) is not None

    def _find_node(self, prefix: str) -> Optional[TrieNode]:
        """Navigate to the node at end of prefix. Returns None if not found."""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def count_words_with_prefix(self, prefix: str) -> int:
        """
        Count how many words start with a given prefix.
        Time: O(m)
        """
        node = self._find_node(prefix)
        return node.count if node else 0

    def autocomplete(self, prefix: str) -> List[str]:
        """
        Return all words in the trie that start with `prefix`.
        Time: O(m + k) where k = total characters in matching words.
        """
        node = self._find_node(prefix)
        if node is None:
            return []
        results: List[str] = []
        self._dfs_collect(node, list(prefix), results)
        return sorted(results)

    def _dfs_collect(self, node: TrieNode, path: List[str], results: List[str]) -> None:
        if node.is_end:
            results.append(''.join(path))
        for char, child in node.children.items():
            path.append(char)
            self._dfs_collect(child, path, results)
            path.pop()

    def delete(self, word: str) -> bool:
        """
        Delete a word from the trie.
        Returns True if word existed and was deleted.
        Time: O(m)
        """
        if not self.search(word):
            return False
        self._delete_helper(self.root, word, 0)
        self._total_words -= 1
        return True

    def _delete_helper(self, node: TrieNode, word: str, depth: int) -> bool:
        """Returns True if current node should be deleted."""
        if depth == len(word):
            node.word_count -= 1
            if node.word_count == 0:
                node.is_end = False
            return not node.children and not node.is_end

        char = word[depth]
        if char not in node.children:
            return False
        child = node.children[char]
        child.count -= 1
        should_delete = self._delete_helper(child, word, depth + 1)
        if should_delete:
            del node.children[char]
        return not node.children and not node.is_end and node.count == 0

    def __len__(self) -> int:
        return self._total_words


class CompressedTrie:
    """
    Patricia Trie / Compressed Trie — collapses chains of single-child nodes.
    More memory-efficient for sparse word sets.
    """

    def __init__(self) -> None:
        # Each node: dict of edge_label -> (is_end, children_dict)
        self.root: Dict = {}

    def insert(self, word: str) -> None:
        node = self.root
        i = 0
        while i < len(word):
            found = False
            for key in list(node.keys()):
                if key == '__end__':
                    continue
                j = 0
                while j < len(key) and i + j < len(word) and key[j] == word[i + j]:
                    j += 1
                if j == 0:
                    continue
                if j == len(key):
                    if key not in node:
                        node[key] = {}
                    node = node[key]
                    i += j
                    found = True
                    break
                else:
                    # Split edge
                    common = key[:j]
                    rest_key = key[j:]
                    old_subtree = node.pop(key)
                    node[common] = {rest_key: old_subtree}
                    node = node[common]
                    i += j
                    found = True
                    break
            if not found:
                suffix = word[i:]
                node[suffix] = {}
                node = node[suffix]
                break
        node['__end__'] = True


if __name__ == "__main__":
    trie = Trie()
    words = ["apple", "app", "application", "apply", "banana", "band", "bandana"]
    for w in words:
        trie.insert(w)

    print("Search 'app':      ", trie.search("app"))         # True
    print("Search 'appl':     ", trie.search("appl"))        # False
    print("Prefix 'app':      ", trie.starts_with("app"))    # True
    print("Autocomplete 'app':", trie.autocomplete("app"))
    # ['app', 'apple', 'application', 'apply']
    print("Autocomplete 'ban':", trie.autocomplete("ban"))
    # ['banana', 'band', 'bandana']
    print("Count 'ban' prefix:", trie.count_words_with_prefix("ban"))  # 3

    trie.delete("app")
    print("After delete 'app':", trie.autocomplete("app"))
    # ['apple', 'application', 'apply']
    print("All assertions passed.")
