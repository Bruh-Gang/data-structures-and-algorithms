"""
Binary Search Tree (BST)
========================
Operations:
    insert:   O(h) average O(log n), worst O(n) (degenerate)
    search:   O(h)
    delete:   O(h)
    traversal: O(n)

where h = height of tree. Degenerates to linked list on sorted input.
Use AVL or Red-Black tree for guaranteed O(log n).
"""

from __future__ import annotations
from typing import Optional, List, Iterator


class BSTNode:
    """A node in a Binary Search Tree."""

    def __init__(self, key: int) -> None:
        self.key: int = key
        self.left: Optional[BSTNode] = None
        self.right: Optional[BSTNode] = None


class BinarySearchTree:
    """
    Binary Search Tree with full insert, delete, search, and traversal operations.

    Invariant: For every node n,
        all keys in n.left  < n.key
        all keys in n.right > n.key
    """

    def __init__(self) -> None:
        self.root: Optional[BSTNode] = None
        self._size: int = 0

    # -------------------------------------------------------------------------
    # Insert
    # -------------------------------------------------------------------------

    def insert(self, key: int) -> None:
        """
        Insert a key into the BST.
        Duplicate keys are ignored.

        Time:  O(h)
        Space: O(h) recursive stack
        """
        self.root, inserted = self._insert(self.root, key)
        if inserted:
            self._size += 1

    def _insert(self, node: Optional[BSTNode], key: int) -> tuple[Optional[BSTNode], bool]:
        if node is None:
            return BSTNode(key), True
        if key < node.key:
            node.left, inserted = self._insert(node.left, key)
        elif key > node.key:
            node.right, inserted = self._insert(node.right, key)
        else:
            return node, False  # Duplicate
        return node, inserted

    # -------------------------------------------------------------------------
    # Search
    # -------------------------------------------------------------------------

    def search(self, key: int) -> bool:
        """
        Return True if key exists in the tree.

        Time:  O(h)
        """
        return self._search(self.root, key)

    def _search(self, node: Optional[BSTNode], key: int) -> bool:
        if node is None:
            return False
        if key == node.key:
            return True
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

    # -------------------------------------------------------------------------
    # Delete
    # -------------------------------------------------------------------------

    def delete(self, key: int) -> None:
        """
        Delete a key from the BST.
        Uses in-order successor (minimum of right subtree) replacement.

        Time: O(h)
        """
        self.root, deleted = self._delete(self.root, key)
        if deleted:
            self._size -= 1

    def _delete(self, node: Optional[BSTNode], key: int) -> tuple[Optional[BSTNode], bool]:
        if node is None:
            return None, False
        deleted = False
        if key < node.key:
            node.left, deleted = self._delete(node.left, key)
        elif key > node.key:
            node.right, deleted = self._delete(node.right, key)
        else:
            deleted = True
            if node.left is None:
                return node.right, deleted
            elif node.right is None:
                return node.left, deleted
            else:
                # Replace with in-order successor (min of right subtree)
                successor = self._min_node(node.right)
                node.key = successor.key
                node.right, _ = self._delete(node.right, successor.key)
        return node, deleted

    def _min_node(self, node: BSTNode) -> BSTNode:
        while node.left is not None:
            node = node.left
        return node

    # -------------------------------------------------------------------------
    # Traversals
    # -------------------------------------------------------------------------

    def inorder(self) -> List[int]:
        """Return keys in sorted (in-order) sequence. Time: O(n)"""
        result: List[int] = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node: Optional[BSTNode], result: List[int]) -> None:
        if node:
            self._inorder(node.left, result)
            result.append(node.key)
            self._inorder(node.right, result)

    def preorder(self) -> List[int]:
        """Root-Left-Right traversal. Time: O(n)"""
        result: List[int] = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node: Optional[BSTNode], result: List[int]) -> None:
        if node:
            result.append(node.key)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self) -> List[int]:
        """Left-Right-Root traversal. Time: O(n)"""
        result: List[int] = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node: Optional[BSTNode], result: List[int]) -> None:
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.key)

    def level_order(self) -> List[List[int]]:
        """BFS level-by-level traversal. Time: O(n)"""
        if not self.root:
            return []
        from collections import deque
        result: List[List[int]] = []
        queue = deque([self.root])
        while queue:
            level_size = len(queue)
            level = []
            for _ in range(level_size):
                node = queue.popleft()
                level.append(node.key)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level)
        return result

    # -------------------------------------------------------------------------
    # Utility
    # -------------------------------------------------------------------------

    def height(self) -> int:
        """Return height of the tree. Time: O(n)"""
        return self._height(self.root)

    def _height(self, node: Optional[BSTNode]) -> int:
        if node is None:
            return -1
        return 1 + max(self._height(node.left), self._height(node.right))

    def __len__(self) -> int:
        return self._size

    def __contains__(self, key: int) -> bool:
        return self.search(key)


if __name__ == "__main__":
    bst = BinarySearchTree()
    for v in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(v)

    print("Inorder:    ", bst.inorder())     # [20, 30, 40, 50, 60, 70, 80]
    print("Preorder:   ", bst.preorder())    # [50, 30, 20, 40, 70, 60, 80]
    print("Postorder:  ", bst.postorder())   # [20, 40, 30, 60, 80, 70, 50]
    print("Level order:", bst.level_order()) # [[50], [30, 70], [20, 40, 60, 80]]
    print("Height:     ", bst.height())      # 2
    print("Search 40:  ", bst.search(40))    # True
    print("Search 99:  ", bst.search(99))    # False

    bst.delete(30)
    print("After del 30:", bst.inorder())    # [20, 40, 50, 60, 70, 80]
