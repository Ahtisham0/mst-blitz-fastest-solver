![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)
![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ahtisham0/mst-blitz-fastest-solver/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ahtisham0/mst-blitz-fastest-solver/reward.svg)

# Minimum Spanning Tree Blitz — Fastest Solver

Exact MST total-weight solver in Python 3.13, standard library only.
Reads the graph from `/input/<id>.in`, writes the answer to `/output/<id>.out`.

Approach: plain Kruskal, tuned for speed — one C-speed pass parses the
whole file (`map(int, data.split())`), edges are sorted as `(weight, u, v)`
tuples, and the union-find is iterative with path halving and union by
size, all inside a function so the hot loop uses fast locals. It stops as
soon as `n - 1` edges are taken. Answer is the exact integer total (big
ints, past 2^63), or `-1` when the graph is disconnected.

Verified: all 6 public examples byte-exact, practice test in ~0.13s,
and a max-size random stress test (50,000 vertices, 100,000 edges,
weights up to 2^62 - 1) in ~0.27s.
