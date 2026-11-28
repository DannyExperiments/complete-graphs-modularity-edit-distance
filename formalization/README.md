# Lean certificate

`ModularityAudit.positive_iff` is checked using Lean 4.30.0 and its standard library.

For integer internal edge counts a and b and crossing count c, the bipartition numerator equals 2(4ab − c²). The numerator is strictly positive exactly when c² < 4ab. Interpreting the sign as the sign of modularity requires a graph with at least one edge. The graph edit construction and the complete-graph lower bound are proved in the paper.

[Source](Q2659Cut.lean) · [Verification workflow](../.github/workflows/lean.yml)

To replay from the repository root with Lean 4.30.0 installed, run

```sh
lean -DwarningAsError=true formalization/Q2659Cut.lean
```

The source requests an axiom report. The GitHub Actions workflow downloads the pinned compiler, verifies its SHA-256 and checks the source with warnings treated as errors.
