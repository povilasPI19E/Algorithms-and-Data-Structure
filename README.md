# Algorithms and Data Structures

A collection of common algorithms and data structures implemented in Python.
Each implementation includes complexity analysis and a runnable example in the `__main__` block.

---

## 📂 Repository Structure

```
.
├── Sorting/
│   ├── bubble_sort.py
│   ├── selection_sort.py
│   ├── insertion_sort.py
│   ├── merge_sort.py
│   └── quick_sort.py
├── Searching/
│   ├── linear_search.py
│   └── binary_search.py
├── Data_Structures/
│   ├── linked_list.py
│   ├── stack.py
│   ├── queue.py
│   ├── binary_search_tree.py
│   └── hash_map.py
└── Graphs/
    ├── bfs.py
    └── dfs.py
```

---

## 🔃 Sorting Algorithms

| Algorithm | Best | Average | Worst | Space | Stable |
|---|---|---|---|---|---|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | ❌ |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | ✅ |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | ❌ |

### Bubble Sort
Repeatedly swaps adjacent elements that are out of order. Simple but inefficient for large datasets.
```bash
python Sorting/bubble_sort.py
```

### Selection Sort
Finds the minimum element and places it at the beginning of the unsorted portion.
```bash
python Sorting/selection_sort.py
```

### Insertion Sort
Builds the sorted array one element at a time by inserting each element into its correct position.
```bash
python Sorting/insertion_sort.py
```

### Merge Sort
Divide-and-conquer: splits the array, recursively sorts each half, then merges.
```bash
python Sorting/merge_sort.py
```

### Quick Sort
Divide-and-conquer: picks a pivot and partitions the array around it, then recursively sorts each part.
```bash
python Sorting/quick_sort.py
```

---

## 🔎 Searching Algorithms

| Algorithm | Best | Average | Worst | Space | Prerequisite |
|---|---|---|---|---|---|
| Linear Search | O(1) | O(n) | O(n) | O(1) | None |
| Binary Search | O(1) | O(log n) | O(log n) | O(1) iter / O(log n) rec | Sorted array |

### Linear Search
Scans every element from left to right until the target is found.
```bash
python Searching/linear_search.py
```

### Binary Search
Repeatedly halves the search interval. Requires the input array to be sorted.
Both iterative and recursive variants are provided.
```bash
python Searching/binary_search.py
```

---

## 🗂️ Data Structures

### Linked List
A sequence of nodes where each node stores a value and a pointer to the next node.

| Operation | Time |
|---|---|
| Prepend | O(1) |
| Append | O(n) |
| Insert at position | O(n) |
| Delete | O(n) |
| Search | O(n) |

```bash
python Data_Structures/linked_list.py
```

### Stack (LIFO)
Elements are added and removed from the same end (top).

| Operation | Time |
|---|---|
| Push | O(1) |
| Pop | O(1) |
| Peek | O(1) |

```bash
python Data_Structures/stack.py
```

### Queue (FIFO)
Elements are added at the rear and removed from the front.

| Operation | Time |
|---|---|
| Enqueue | O(1) |
| Dequeue | O(1) |
| Front | O(1) |

```bash
python Data_Structures/queue.py
```

### Binary Search Tree (BST)
A tree where each node's left subtree contains only smaller values and the right subtree only larger values.

| Operation | Average | Worst |
|---|---|---|
| Insert | O(log n) | O(n) |
| Search | O(log n) | O(n) |
| Delete | O(log n) | O(n) |

Traversals: in-order, pre-order, post-order.
```bash
python Data_Structures/binary_search_tree.py
```

### Hash Map
Maps keys to values using a hash function. Collisions are handled by separate chaining.

| Operation | Average | Worst |
|---|---|---|
| Set | O(1) | O(n) |
| Get | O(1) | O(n) |
| Delete | O(1) | O(n) |

```bash
python Data_Structures/hash_map.py
```

---

## 🌐 Graph Algorithms

### Breadth-First Search (BFS)
Explores neighbours level by level using a queue.  
**Time:** O(V + E) | **Space:** O(V)  
Also includes a `bfs_shortest_path` helper.
```bash
python Graphs/bfs.py
```

### Depth-First Search (DFS)
Explores as far as possible along each branch before backtracking.  
**Time:** O(V + E) | **Space:** O(V)  
Includes recursive, iterative, and cycle-detection variants.
```bash
python Graphs/dfs.py
```

---

## ▶️ Running the Examples

Any file can be run directly to see its built-in example:
```bash
python <path-to-file>
```

Python 3.7 or higher is required.
