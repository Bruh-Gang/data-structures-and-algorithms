"""
AVL Tree — Self-Balancing Binary Search Tree
============================================
Time Complexity (all operations): O(log n) guaranteed
Space Complexity: O(n)

An AVL tree maintains balance by keeping the height difference
(balance factor) between left and right subtrees within {-1, 0, 1}.
Rebalancing uses single and double rotations.
"""

from __future__ import annotations
from typing import Optional, List


class AVLNode:
    """Node in an AVL Tree, storing height for balance calculations."""

    def __init__(self, key: int) -> None:
        self.key: int = key
        self.left: Optional[AVLNode] = None
        self.right: Optional[AVLNode] = None
        self.height: int = 1  # New node is initially a leaf


def _height(node: Optional[AVLNode]) -> int:
    return node.height if node else 0


def _balance_factor(node: Optional[AVLNode]) -> int:
    if node is None:
        return 0
    return _height(node.left) - _height(node.right)


def _update_height(node: AVLNode) -> None:
    node.height = 1 + max(_height(node.left), _height(node.right))


def _rotate_right(y: AVLNode) -> AVLNode:
    """
    Right rotation around node y.

         y                x
        / \\              / \\
       x   T3   -->    T1   y
      / \\                  / \\
     T1  T2               T2  T3
    """
    x = y.left
    T2 = x.right
    x.right = y
    y.left = T2
    _update_height(y)
    _update_height(x)
    return x


def _rotate_left(x: AVLNode) -> AVLNode:
    """
    Left rotation around node x.

       x                  y
      / \\                / \\
     T1   y    -->      x   T3
         / \\           / \\
        T2  T3         T1  T2
    """
    y = x.right
    T2 = y.left
    y.left = x
    x.right = T2
    _update_height(x)
    _update_height(y)
    return y


def _rebalance(node: AVLNode) -> AVLNode:
    """
    Check balance factor and apply appropriate rotation(s).
    Returns the new root of this subtree after rebalancing.
    """
    _update_height(node)
    bf = _balance_factor(node)

    # Left-heavy
    if bf > 1:
        if _balance_factor(node.left) < 0:
            # Left-Right case: double rotation
            node.left = _rotate_left(node.left)
        return _rotate_right(node)

    # Right-heavy
    if bf < -1:
        if _balance_factor(node.right) > 0:
            # Right-Left case: double rotation
            node.right = _rotate_right(node.right)
        return _rotate_left(node)

    return node  # Already balanced


class AVLTree:
    """
    Self-balancing AVL Tree with O(log n) insert, delete, and search.
    """

    def __init__(self) -> None:
        self.root: Optional[AVLNode] = None
        self._size: int = 0

    # -------------------------------------------------------------------------
    # Insert
    # -------------------------------------------------------------------------

    def insert(self, key: int) -> None:
        """Insert key and rebalance. O(log n)."""
        self.root, inserted = self._insert(self.root, key)
        if inserted:
            self._size += 1

    def _insert(self, node: Optional[AVLNode], key: int) -> tuple[Optional[AVLNode], bool]:
        if node is None:
            return AVLNode(key), True
        if key < node.key:
            node.left, inserted = self._insert(node.left, key)
        elif key > node.key:
            node.right, inserted = self._insert(node.right, key)
        else:
            return node, False  # Duplicate
        return _rebalance(node), inserted

    # -------------------------------------------------------------------------
    # Delete
    # -------------------------------------------------------------------------

    def delete(self, key: int) -> None:
        """Delete key and rebalance. O(log n)."""
        self.root, deleted = self._delete(self.root, key)
        if deleted:
            self._size -= 1

    def _delete(self, node: Optional[AVLNode], key: int) -> tuple[Optional[AVLNode], bool]:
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
            # In-order successor
            successor = self._min_node(node.right)
            node.key = successor.key
            node.right, _ = self._delete(node.right, successor.key)
        return _rebalance(node), deleted

    def _min_node(self, node: AVLNode) -> AVLNode:
        while node.left:
            node = node.left
        return node

    # -------------------------------------------------------------------------
    # Search
    # -------------------------------------------------------------------------

    def search(self, key: int) -> bool:
        """Search for key. O(log n)."""
        node = self.root
        while node:
            if key == node.key:
                return True
            elif key < node.key:
                node = node.left
            else:
                node = node.right
        return False

    # -------------------------------------------------------------------------
    # Traversal
    # -------------------------------------------------------------------------

    def inorder(self) -> List[int]:
        """Return sorted keys. O(n)."""
        result: List[int] = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node: Optional[AVLNode], result: List[int]) -> None:
        if node:
            self._inorder(node.left, result)
            result.append(node.key)
            self._inorder(node.right, result)

    def height(self) -> int:
        return _height(self.root)

    def __len__(self) -> int:
        return self._size


if __name__ == "__main__":
    avl = AVLTree()
    # Insert in sorted order — would degenerate plain BST, but not AVL
    for v in [10, 20, 30, 40, 50, 25]:
        avl.insert(v)

    print("Inorder:", avl.inorder())   # [10, 20, 25, 30, 40, 50]
    print("Height: ", avl.height())   # Should be ~3, not 5
    assert avl.inorder() == sorted([10, 20, 30, 40, 50, 25])
    assert avl.height() <= 4         # Balanced guarantee

    avl.delete(30)
    print("After delete 30:", avl.inorder())
    print("All assertions passed.")
