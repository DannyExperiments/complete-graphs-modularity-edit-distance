# Claims and evidence

| Claim | Status | Evidence |
|---|---|---|
| Every simple graph of order n ≥ 4 reaches strictly positive modularity with at most ⌊n/2⌋+1 edits. | Internally reviewed proof | [Full proof](PROOF.md), [mathematical audit](audits/MATHEMATICAL_AUDIT.md) |
| The complete graph attains the bound. | Published prior theorem | [McDiarmid and Skerman, Theorem 1](https://doi.org/10.37236/12644) |
| For a partition with internal counts a,b and cross count c, positivity is equivalent to 4ab>c². | Published characterization and direct algebra | [Louf, McDiarmid and Skerman, Proposition 1.7](https://doi.org/10.4230/LIPIcs.ITCS.2024.78), [proof](PROOF.md) |
| The dense-case averaging argument yields a polynomial-time construction. | Internally reviewed proof | [Proof](PROOF.md), [audit](audits/MATHEMATICAL_AUDIT.md) |
| Both exact methods give the same distributions at orders 4, 5 and 6. | Computational | [Replay, counts and scope](verification/README.md) |
| Historical priority of the universal upper bound | Bounded literature search | [Sources and overlap](audits/LITERATURE.md) |

### Scoped Lean result

For integer internal edge counts a and b and crossing count c, the bipartition numerator equals 2(4ab − c²). The numerator is strictly positive exactly when c² < 4ab. Interpreting the sign as the sign of modularity requires a graph with at least one edge. The graph edit construction and the complete-graph lower bound are proved in the paper. [Declaration and replay](formalization/README.md)
