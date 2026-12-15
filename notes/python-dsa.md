# Python DSA Practice — essential notes

Repo topic: `python-dsa` · 20 lessons · full lessons live in that repo.

## Topics
- **1. Big-O notation and complexity analysis** — Measuring growth, best/worst/average cases, and proving an algorithm fits its latency budget.
  - Real-world: Choosing between O(n log n) sort and O(n) hash-count for a 10M-row analytics job.
- **2. Arrays and strings** — Two pointers, sliding window, prefix sums and in-place manipulation.
  - Real-world: Streaming log parsers and text search in support-ticket triage.
- **3. Hashing: maps, sets and counting** — Hash collisions, load factor, frequency maps and dedup patterns.
  - Real-world: Session stores, caches and plagiarism/duplicate detection.
- **4. Linked lists** — Singly/doubly linked traversal, reversal, cycle detection (Floyd).
  - Real-world: LRU caches and undo stacks where O(1) splice beats array shifts.
- **5. Stacks and queues** — LIFO/FIFO semantics, monotonic stacks, deque-based structures.
  - Real-world: Expression parsers, BFS frontiers and rate limiters.
- **6. Recursion and backtracking** — Base cases, call-stack reasoning, pruning search trees.
  - Real-world: Sudoku/config solvers, route planners and file-tree walks.
- **7. Sorting algorithms** — Comparison sorts, stability, radix/counting sort and when each wins.
  - Real-world: Sorting invoices by due date and top-K leaderboards.
- **8. Searching: binary search family** — Lower/upper bound, rotated arrays, search on answer space.
  - Real-world: Finding a package in a sorted warehouse index in O(log n).
- **9. Trees: traversal and BSTs** — Pre/in/post-order, level order, BST invariants, balanced trees.
  - Real-world: ASTs, org charts, file systems and indexed lookups.
- **10. Heaps and priority queues** — Heap property, heapq, top-K and streaming medians.
  - Real-world: Job schedulers, Dijkstra frontiers and leaderboard maintenance.
- **11. Graphs: BFS, DFS, topological sort** — Adjacency structures, visited sets, cycle detection, Kahn's algorithm.
  - Real-world: Dependency graphs (build systems), social/web crawlers.
- **12. Shortest paths: Dijkstra and Bellman-Ford** — Relaxation, negative edges, and complexity trade-offs.
  - Real-world: Network routing tables and map navigation ETA.
- **13. Union-Find / DSU** — Path compression + union by rank for connectivity queries.
  - Real-world: Detecting circles in friend networks and image segmentation.
- **14. Greedy algorithms** — Local optimality proofs, interval scheduling, activity selection.
  - Real-world: Cash dispensing, task scheduling and Huffman coding.
- **15. Dynamic programming** — Memoisation vs tabulation, overlapping subproblems, state design.
  - Real-world: Edit distance (spell-check), knapsack (cargo) and LCS (diff tools).
- **16. Segment trees and BIT/Fenwick** — Range queries with point updates in O(log n).
  - Real-world: Live dashboards: range revenue totals updating every transaction.
- **17. Bit manipulation** — Masks, XOR tricks, bitsets and packed flags.
  - Real-world: Permission bitflags and compact feature vectors in embedded systems.
- **18. Sliding window and two pointers (advanced)** — Fixed/variable windows, monotonic deques for subarray extrema.
  - Real-world: Longest-substring log analysis and streaming window aggregates.
- **19. Trie and string matching** — Prefix trees, KMP rolling hash basics.
  - Real-world: Autocomplete and dictionary spell-check at scale.
- **20. Interview patterns and timed practice** — Recognising problem families from cues and writing clean timed solutions.
  - Real-world: System-design-candidate loops and competitive programming.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
