# Complete graphs maximize the edit distance to positive modularity

Colin McDiarmid and Fiona Skerman, [*On graphs with modularity zero or near-zero*, EJC 33(3) (2026), Question 4, printed/PDF p. 3](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i3p51/pdf/#page=3):

> Is it true that, for each graph H with n ≥ 4 vertices, we have δ(H) ≤ δ(K_n)?

Here δ is the minimum number of single-edge additions or deletions on the same vertex set needed to make standard Newman–Girvan modularity positive. **Yes.** Let k=⌊n/2⌋+1. We prove δ(H)≤k for every simple H. Equality for K_n is [the source's Theorem 1, printed/PDF p. 2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i3p51/pdf/#page=2): an optimal edit to K_n only needs deletions, and its minimum number is exactly k.

## 1. A random-cut identity

For a partition A,B of the vertex set, write a and b for the internal edge counts and c for the crossing edge count, so m=a+b+c. If m>0, the modularity of this partition is
```
(a+b)/m − [(2a+c)^2+(2b+c)^2]/(4m^2) = (4ab−c^2)/(2m^2).
```
In particular, 4ab>c² suffices. For the published characterization by bipartitions see [Louf, McDiarmid and Skerman, Proposition 1.7](https://doi.org/10.4230/LIPIcs.ITCS.2024.78).

Choose the vertex signs X_v independently and fairly, using the signs to specify A and B. Then E c=m/2. An edge contributes (X_u+X_v)/2 to a−b, so E[(a−b)²]=(1/4)∑_v d(v)². For the virtual score
```
S = 4ab−(c−k)^2 = m^2−2(m−k)c−k^2−(a−b)^2
```
we obtain E S = k(m−k)−(1/4)∑_v d(v)². Any cut with S>0 has a,b>0. Keep both internal edge sets and delete min(c,k) crossing edges. The new crossing count max(c−k,0) has square at most (c−k)². Thus the post-edit graph has positive modularity. This reasoning also handles c<k; it does not assume that exactly k crossing edges exist.

## 2. Ensuring strict positivity in the dense case

For completeness, [de Caen's degree-square inequality](https://doi.org/10.1016/S0012-365X(97)00213-6) has the following incidence-matrix proof. Let N=binom(n,2), B the unsigned vertex–edge incidence matrix of K_n, and x the length-N edge indicator of H. Write x=(m/N)1+y, with y perpendicular to 1 and squared norm m−m²/N. Then Bx is the degree vector, B1=(n−1)1, and By is perpendicular to 1 because every column sum is 2. The matrix BBᵀ=(n−2)I+J, with J all ones. For z=By, one has ||Bᵀz||²=(n−2)||z||²; Cauchy–Schwarz in ||z||²=⟨Bᵀz,y⟩ gives ||z||²≤(n−2)||y||², including z=0. It follows that
```
∑ d(v)^2 ≤ 4m^2/n + (n−2)(m−m^2/N) = m(n−2)+2m^2/(n−1).
```
Thus E S ≥ F(m)=k(m−k)−m(n−2+2m/(n−1))/4. This is concave in m. For n≥6 we apply it on [n+1,N]; the endpoint evaluations are

| n | F(n+1) | F(N) |
|---|---:|---:|
| even n≥6 | (n²−5n−4)/(4(n−1)) | (n−4)(2n+1)/4 |
| odd n≥7 | (n+1)(n−5)/(4(n−1)) | (n²−4n−1)/4 |

All are positive in the indicated ranges. For n=5, F(7)=5/8 and F(10)=1, so it also covers m≥7. In these cases the argument gives an actual polynomial-time edit algorithm: fix the signs one at a time, each time taking the value giving the larger conditional expectation. The displayed expressions only require expectations of first and second degree monomials in independent signs, with unassigned signs fair; they can be evaluated with integer arithmetic after clearing denominators. The final S is positive.

## 3. Remaining graphs

**n≥6 and m≤n.** The average degree sum of a distinct vertex pair is 4m/n≤4. Pick u,v with degree sum at most four. If their complement B contains an edge, put A={u,v}, insert uv if it is missing, and delete all but at most one crossing edge. If uv was missing, c≤4 and this costs at most 1+3=4. If uv existed, c≤2 and this costs at most one. Since both parts now contain an edge and the cut contains at most one, the resulting partition has positive modularity. If B was edgeless, m≤4 since all edges meet A. For m>0 keep any one edge, delete the others, and add an edge disjoint from the kept one, at cost at most m. If m=0 add two disjoint edges. All costs are at most k≥4.

**n=4 or n=5 with m≤6.** Here k=3. If there are two disjoint edges, put the endpoints of one in A and the endpoints of the other in B, with any remaining vertices in B. Then a,b≥1 and c≤m−2≤4. Delete at most three crossing edges to leave at most one. Otherwise a nonempty graph is a star or a triangle, up to isolated vertices. Indeed, choose two adjacent edges if possible. If not all edges meet their shared vertex, the two other endpoints form an edge, completing the triangle. Any edge meeting every edge of that triangle must itself be a triangle edge. If there is at most one initial edge the star assertion is immediate. With m≤3 keep an edge, delete the others, and add a disjoint edge (or add two edges to the empty graph). The only remaining possibility is the four-edge star on five vertices. Join two leaves and delete their two old edges to the center, giving two edge-containing components in three edits. This finishes all cases.

## Source and overlap check

The exact journal question and sharp complete-graph lower bound were checked against the final paper, DOI 10.37236/12644, and the [latest author preprint, v3](https://arxiv.org/html/2311.06875v3#S1). The journal conclusion, p. 42, still records the full question as open; its specific complete/complete-bipartite formulas and random near-complete graph results do not establish the arbitrary-graph edit bound. The degree inequality is known, credited above, and has no edit operation in its conclusion. The extra argument is the shifted cut-score identity (with strict sign after truncating the deletion count), the threshold calculation, and the complementary sparse edit construction. Searches using the paper title, question number, arbitrary-graph edit phrasing, and degree-square technique did not locate an exact earlier resolution or a broader directly applicable result. No claim of priority or external refereeing.
