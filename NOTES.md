# Build notes

Entry for make.fun bounty
`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`
(Minimum Spanning Tree Blitz, $2, fastest exact solver wins).
Built 2026-12-11 with a recorded Gemini CLI session (gemini-3.5-flash-lite);
`main.py` and `test_mst.py` were written and edited inside that session.

## Spec recap (from kit RULES.txt / competition.yaml)

- `main.py` at repo root, Python 3.13, stdlib only, no network.
- Reads the only file in `/input` (`<id>.in`), writes `/output/<id>.out`;
  stdin/stdout are not used in grading.
- `1 <= n <= 50000`, `0 <= m <= 100000`, `0 <= w < 2^62`; loops and parallel
  edges occur; answer may exceed 2^63 (up to ~9.1e22), exact integer or `-1`.
- 8 hidden tests (dense complete graph, repeated weights 1/2/3, long chain,
  star, two disconnected shapes, loops+parallel edges at 2^53..2^54, zeros and
  giants), wall cap 1.05–1.28 s per test including interpreter start.
  Reference plain Kruskal: 0.23–0.32 s per hidden test on the graders.

## Design

Kruskal: C-speed tokenization via `map(int, data.split())`, edges packed into
single ints `(w<<32)|(u<<16)|v` in one comprehension (self-loops dropped),
`list.sort()` on ints, inlined union-find (path halving + union by size),
early exit at `n-1` unions, `-1` if edges run out first.

## Measured (local, Python 3.12)

Variant benchmark, in-process solve on random n=50000/m=100000, weights < 2^62,
min of 5: per-token `int(next(it))` + tuple edges + `sort(key=...)` 221 ms;
`map(int,...)` + tuples + plain sort 230 ms; packed ints with loop filter
184 ms; packed ints without loop filter 199 ms. Packed ints adopted (~17%
faster than the first version).

Verification after the optimization edit:

- 7/7 public examples match reference outputs; practice test
  (17600 v / 50600 e) ~130 ms via argv fallback, 151 ms wall through the real
  `/input` -> `/output` path.
- 300 random small graphs (n<=40, loops, parallel edges, weights 0 / 1..3 /
  up to 2^62-1, disconnected) match an independent heap-Prim reference,
  0 mismatches.
- Random n=50000/m=100000 connected graph: ~0.24 s end-to-end including
  interpreter start, well inside the 1.05 s tightest cap.
