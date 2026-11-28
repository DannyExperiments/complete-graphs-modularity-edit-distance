# Claim scope and limitations

The input is a finite undirected simple graph on a fixed set of at least four vertices. An edit inserts a missing edge or deletes an existing edge. The objective is strict positivity of standard Newman–Girvan modularity after the edits. Equality for the complete graph is the lower bound established by McDiarmid and Skerman.

The proof provides a polynomial-time construction meeting the universal budget. Determining the exact minimum for each input and characterizing all extremizers in arbitrary orders are separate problems. The census determines each distance only at orders four through six. Other modularity models can have different thresholds. The [Lean certificate](formalization/README.md) proves the cut identity and its positivity criterion. The universal edit bound and sharpness proof remain in the manuscript. External peer review is pending.
