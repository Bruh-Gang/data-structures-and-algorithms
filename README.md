# data-structures-and-algorithms

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![ACSL](https://img.shields.io/badge/ACSL-Contest--Ready-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Competitive Programming](https://img.shields.io/badge/Competitive-Programming-red)

> ACSL-style competitive CS — data structures, algorithms, and contest-ready implementations in Python.

---

## Overview

This repository contains hand-written, well-documented implementations of core data structures and algorithms, built for **ACSL** (American Computer Science League) contest prep and general competitive programming. Every implementation includes:

- Full docstrings with parameter and return-type documentation
- Time and space complexity analysis in comments
- Both iterative and recursive variants where applicable
- Edge-case handling

---

## Repository Structure

```
data-structures-and-algorithms/
├── src/
│   ├── sorting/
│   │   ├── quicksort.py          # O(n log n) average, in-place
│   │   ├── mergesort.py          # O(n log n) stable sort
│   │   ├── heapsort.py           # O(n log n) heap-based
│   │   └── radix.py              # O(nk) non-comparative
│   ├── trees/
│   │   ├── bst.py                # Binary Search Tree
│   │   ├── avl.py                # Self-balancing AVL Tree
│   │   └── segment_tree.py       # Range query segment tree
│   ├── graphs/
│   │   ├── dijkstra.py           # Single-source shortest path
│   │   ├── bfs_dfs.py            # Breadth/depth-first search
│   │   ├── union_find.py         # Disjoint Set Union (DSU)
│   │   └── topological_sort.py   # Kahn's + DFS-based
│   ├── dp/
│   │   ├── knapsack.py           # 0/1 Knapsack
│   │   ├── lcs.py                # Longest Common Subsequence
│   │   ├── matrix_chain.py       # Matrix chain multiplication
│   │   └── coin_change.py        # Minimum coins / count ways
│   └── strings/
│       ├── kmp.py                # Knuth-Morris-Pratt
│       ├── trie.py               # Prefix trie
│       └── rabin_karp.py         # Rolling hash search
├── contests/
│   └── acsl_solutions.py         # ACSL-style problems with solutions
└── notebooks/
    └── complexity_analysis.ipynb # Big O analysis with timings
```

---

## Problem Categories

| Category | Algorithms Covered |
|---|---|
| Sorting | QuickSort, MergeSort, HeapSort, Radix Sort |
| Trees | BST, AVL, Segment Tree, Fenwick Tree |
| Graphs | Dijkstra, BFS/DFS, Topological Sort, Union-Find |
| Dynamic Programming | Knapsack, LCS, Matrix Chain, Coin Change |
| String Algorithms | KMP, Trie, Rabin-Karp |
| ACSL Contests | LIFO/FIFO, prefix notation, recursion, boolean algebra |

---

## Quick Start

```bash
git clone https://github.com/Bruh-Gang/data-structures-and-algorithms.git
cd data-structures-and-algorithms
python -m pytest tests/  # if tests are added
```

### Example: QuickSort

```python
from src.sorting.quicksort import quicksort

arr = [64, 34, 25, 12, 22, 11, 90]
result = quicksort(arr)
print(result)  # [11, 12, 22, 25, 34, 64, 90]
```

### Example: Dijkstra

```python
from src.graphs.dijkstra import dijkstra

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('C', 2), ('D', 5)],
    'C': [('D', 1)],
    'D': []
}
distances = dijkstra(graph, 'A')
# {'A': 0, 'B': 1, 'C': 3, 'D': 4}
```

### Example: Knapsack

```python
from src.dp.knapsack import knapsack_01

weights = [2, 3, 4, 5]
values  = [3, 4, 5, 6]
capacity = 8
print(knapsack_01(weights, values, capacity))  # 10
```

---

## ACSL Focus Areas

ACSL (American Computer Science League) tests four main areas each contest:

1. **LIFO / FIFO Structures** — stacks, queues, deques
2. **Prefix / Postfix / Infix Notation** — expression evaluation and conversion
3. **Recursive Functions** — trace execution, compute output
4. **Boolean Algebra** — simplify expressions, draw truth tables
5. **Computer Number Systems** — base conversion, two's complement

Each of these is represented in `contests/acsl_solutions.py`.

---

## Complexity Reference

| Algorithm | Best | Average | Worst | Space |
|---|---|---|---|---|
| QuickSort | O(n log n) | O(n log n) | O(n²) | O(log n) |
| MergeSort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| HeapSort | O(n log n) | O(n log n) | O(n log n) | O(1) |
| Dijkstra | — | O((V+E) log V) | O((V+E) log V) | O(V) |
| KMP | O(n+m) | O(n+m) | O(n+m) | O(m) |
| Segment Tree (query) | O(log n) | O(log n) | O(log n) | O(n) |

---

## License

MIT © Vijith Velamuri
