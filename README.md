# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun - u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zimingwang290-design/mini-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zimingwang290-design/mini-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard)

Exact minimum spanning tree total weight for graphs up to 50,000 vertices and
100,000 edges with weights in `[0, 2^62)`, written for speed in pure Python 3
(standard library only). Prints `-1` when the graph is disconnected; the total
is an exact arbitrary-precision integer (it can exceed 2^63).

## Algorithm

Kruskal's algorithm, tuned for Python constant factors:

- **Fast parsing** — the whole input is read as bytes and tokenized with
  `map(int, data.split())`, all in C.
- **Packed-int edges** — each edge becomes one integer
  `(w << 32) | (u << 16) | v` (exact because `u, v < 65536` and `w < 2^62`),
  built in a single list comprehension that drops self-loops. Sorting a list
  of plain ints is measurably faster than sorting `(w, u, v)` tuples, and the
  packed order is exactly weight order.
- **Union-find** — iterative find with path halving plus union by size, fully
  inlined in the main loop (no recursion, no function-call overhead).
- **Early exit** — stops as soon as `n - 1` edges are taken; if the edge list
  is exhausted first, the graph is disconnected and the answer is `-1`.

## I/O

In grading, the program reads the only file in `/input` (`<id>.in`) and writes
the answer to `/output/<id>.out`. Input: first line `n m`, then `m` lines of
`u v w` (0-based vertices). Output: one line, the MST total weight or `-1`.
For local testing, if `/input` is absent it falls back to
`python3 main.py <input> <output>`.

## Local results

- All 7 public examples pass, including the 17,600-vertex / 50,600-edge
  practice test (answer `16852277187083699135348`, ~0.13–0.15 s end-to-end).
- 300 random small graphs (loops, parallel edges, zero and near-2^62 weights,
  disconnected cases) match an independent Prim implementation.
- Random `n=50000, m=100000` graph: ~0.24 s end-to-end.

`test_mst.py` reproduces these checks.
