# Complete graphs maximize the edit distance to positive modularity

[![Lean · cut identity](https://github.com/DannyExperiments/complete-graphs-modularity-edit-distance/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/complete-graphs-modularity-edit-distance/actions/workflows/lean.yml)
[![Repository verification](https://github.com/DannyExperiments/complete-graphs-modularity-edit-distance/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/complete-graphs-modularity-edit-distance/actions/workflows/verify.yml) [![Exact verifier replay](https://github.com/DannyExperiments/complete-graphs-modularity-edit-distance/actions/workflows/replay.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/complete-graphs-modularity-edit-distance/actions/workflows/replay.yml) [![PDF build](https://github.com/DannyExperiments/complete-graphs-modularity-edit-distance/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/complete-graphs-modularity-edit-distance/actions/workflows/pdf.yml) [![Version DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24629698.svg)](https://doi.org/10.5281/zenodo.24629698)

Which simple graph on $n$ vertices can require the most edge edits before it has positive Newman–Girvan modularity? **The complete graph attains the maximum.** For every $n\ge4$, at most $\lfloor n/2\rfloor+1$ edge additions or deletions suffice for every graph. McDiarmid and Skerman previously proved that the complete graph needs precisely that many edits. Their Question 4 asks for the comparison with all graphs. [Original question, p. 3](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i3p51/pdf/#page=3)

[Read the paper (PDF)](paper/manuscript.pdf) · [LaTeX source](paper/manuscript.tex) · [Complete proof](PROOF.md) · [Literature review](audits/LITERATURE.md)

## Explore the proof in 3D

![Six vertices split into two triangles. Removing four of the nine cross edges makes the partition have positive modularity.](visualization/edits.gif)

Split the complete graph on six vertices into two triples. Each triple contains three edges. With six cross edges left after three deletions, this partition has score zero. The fourth deletion leaves five cross edges, and the score becomes $1/22>0$. [Download the interactive offline explorer](https://raw.githubusercontent.com/DannyExperiments/complete-graphs-modularity-edit-distance/main/visualization/explorer.zip)

## Why the bound holds

For a division of the vertices into two groups, let $a$ and $b$ count their internal edges and let $c$ count the edges between them. The partition has positive modularity exactly when $4ab>c^2$. A proposed deletion budget $k$ therefore suggests looking for a division with $4ab>(c-k)^2$. In a sufficiently dense graph, independently assigning each vertex to a random side produces a positive expected difference. A bound on the sum of the squared vertex degrees controls the imbalance. In sparse graphs a pair of small total degree lets us build a suitable partition directly, using an insertion if necessary.

Two independent exact calculations agree on the minimum edit distances of all 33,856 labelled graphs on four through six vertices. The proof treats every order. [Reproduce the checks](REPRODUCIBILITY.md) · [Claims and evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Scope](CLAIM_SCOPE_AND_LIMITATIONS.md)

## Citation

DannyExperiments. *Complete graphs maximize the edit distance to positive modularity*. Version 1.0.0. [Version DOI](https://doi.org/10.5281/zenodo.24629698). Internally reviewed research preprint. [Citation metadata](CITATION.cff) · [AI disclosure](AI_DISCLOSURE.md)

## Lean verification

For integer internal edge counts a and b and crossing count c, the bipartition numerator equals 2(4ab − c²). The numerator is strictly positive exactly when c² < 4ab. Interpreting the sign as the sign of modularity requires a graph with at least one edge. The graph edit construction and the complete-graph lower bound are proved in the paper. [Lean source and replay](formalization/README.md)
