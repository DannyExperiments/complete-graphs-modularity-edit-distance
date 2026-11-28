"""Exact multi-source distances in the graph of labelled simple graphs."""
from collections import Counter, deque
from itertools import combinations

for n in range(4, 7):
    edges = list(combinations(range(n), 2))
    size = 1 << len(edges)
    distances = [-1] * size
    queue = deque()
    cuts = []
    for side in range(1, 1 << (n-1)):
        inside = sum(1 << j for j,(u,v) in enumerate(edges) if side >> u & side >> v & 1)
        outside = sum(1 << j for j,(u,v) in enumerate(edges) if (~side) >> u & (~side) >> v & 1)
        cuts.append((inside,outside))
    pop = [bin(g).count('1') for g in range(size)]
    for g in range(size):
        for inside,outside in cuts:
            a,b = pop[g & inside],pop[g & outside]
            m = pop[g]
            # Original Newman-Girvan formula with denominator 4m² cleared.
            c = m-a-b
            if 4*m*(a+b) > (2*a+c)**2 + (2*b+c)**2:
                distances[g] = 0
                queue.append(g)
                break
    while queue:
        g = queue.popleft()
        for j in range(len(edges)):
            h = g ^ (1 << j)
            if distances[h] < 0:
                distances[h] = 1 + distances[g]
                queue.append(h)
    assert min(distances)==0 and max(distances)==distances[-1]==n//2+1
    print(n, sorted(Counter(distances).items()), 'extremizers',sum(x==max(distances) for x in distances) if n<6 else distances.count(max(distances)))
