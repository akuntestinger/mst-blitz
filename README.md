# mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/akuntestinger/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/akuntestinger/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest-solver entry for the make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver Wins". Reads one undirected weighted graph from `/input/<id>.in` and writes the total weight of a minimum spanning tree — or `-1` if the graph is not connected — as a single line to `/output/<id>.out`.

Input format: first line `n m`, then `m` lines `u v w` (0-based vertices, `0 <= w < 2^62`). Exact Python integers throughout, so answers above 2^63 are written in full.

## Run it

```sh
python3 main.py
```

It discovers the single file in `/input` itself, reads it, and writes `/output/<id>.out`. It never reads stdin or writes to stdout.

## Algorithm

Adaptive Kruskal:

- **Parse** at C level: `read()` → `split()` → `map(int, …)`, then edges are built with `zip` over strided slices.
- **Order:** full Timsort of the edges by weight, except on dense graphs (`m > 10n` and `n < 2000`), where a `heapify` + lazy `heappop` only orders edges until the `n-1` tree edges are found.
- **Union-find:** iterative, path halving, union by size; stops as soon as `n-1` edges are taken. Answer is `-1` iff fewer than `n-1` edges were taken (or the free header check `m < n-1` already proves disconnection). `n == 1` answers `0`.
- Loops die naturally in union-find; repeated edges and weight-0 edges are all considered; no floats, no truncation, no dedup.

Python 3.13 standard library only, single file, deterministic.

---

<sub>Entered on [make.fun](https://make.fun/?ref=7jnbeqfe&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
