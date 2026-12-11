"""Minimum Spanning Tree Blitz — Adaptive Kruskal.

Reads the single graph file in /input, writes the MST total weight (or -1
when the graph is not connected) as one line to /output/<id>.out.

Algorithm: Kruskal on exact Python ints. Input is parsed at C level
(read -> split -> map(int)), edges are ordered by weight with Timsort, or
with a lazy heap when the graph is dense (few tree edges needed, many
edges to order). Union-find is iterative with path halving and union by
size. No stdin/stdout use, stdlib only, deterministic, single file.
"""

import os
from heapq import heapify, heappop


def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    # Free header early-exits: one vertex is connected; a tree needs n-1 edges.
    if n == 1:
        total = 0
        taken = 0
    elif m < n - 1:
        total = -1
        taken = -1
    else:
        w = nums[4::3]
        u = nums[2::3]
        v = nums[3::3]
        need = n - 1

        par = list(range(n))
        sz = [1] * n
        total = 0
        taken = 0

        if m > 10 * n and n < 2000:
            # Dense graph: only `need` tree edges are required, so order
            # lazily with a heap instead of sorting every edge.
            edges = list(zip(w, u, v))
            heapify(edges)
            pop = heappop
            while taken < need and edges:
                wt, a, b = pop(edges)
                # find a (path halving)
                while par[a] != a:
                    par[a] = par[par[a]]
                    a = par[a]
                ra = a
                while par[b] != b:
                    par[b] = par[par[b]]
                    b = par[b]
                if ra != b:
                    if sz[ra] < sz[b]:
                        ra, b = b, ra
                    par[b] = ra
                    sz[ra] += sz[b]
                    total += wt
                    taken += 1
        else:
            for wt, a, b in sorted(zip(w, u, v)):
                while par[a] != a:
                    par[a] = par[par[a]]
                    a = par[a]
                ra = a
                while par[b] != b:
                    par[b] = par[par[b]]
                    b = par[b]
                if ra != b:
                    if sz[ra] < sz[b]:
                        ra, b = b, ra
                    par[b] = ra
                    sz[ra] += sz[b]
                    total += wt
                    taken += 1
                    if taken == need:
                        break

        if taken < need:
            total = -1

    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "w") as f:
        f.write(str(total) + "\n")


main()
