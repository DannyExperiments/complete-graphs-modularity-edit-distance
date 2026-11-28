# Exact edit-distance checks

Run `python3 -I verification/check.py` with Python 3.10 or newer. Both standard-library programs run locally without data downloads.

For each of the 33,856 labelled graphs on four, five or six vertices, the first program optimizes the useful edits separately for each bipartition. The second starts with all graphs having a strictly positive bipartition, then finds their distances to every other graph by breadth-first search on single-edge toggles. The published bipartition characterization ensures that every graph of positive modularity is a source of this search. [Louf, McDiarmid and Skerman, Proposition 1.7](https://doi.org/10.4230/LIPIcs.ITCS.2024.78)

| Vertices | Distance 0 | 1 | 2 | 3 | 4 |
|---:|---:|---:|---:|---:|---:|
| 4 | 15 | 33 | 15 | 1 | 0 |
| 5 | 702 | 300 | 21 | 1 | 0 |
| 6 | 30,364 | 2,262 | 126 | 15 | 1 |

The packet program also checks both endpoint identities with exact rational arithmetic at orders 6 through 1,000 and the two dense-case endpoints at order five. The mathematical proof of the identities and the all-orders bound is in the [proof](../PROOF.md).
