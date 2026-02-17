# Kruskal's Algorithm
from disjoint_set import *
def kruskal_mst(n, edges):
    edges.sort(key=lambda x: x[2])  # sort by weight
    ds = DisjointSet(n)

    mst_weight = 0
    mst_edges = []

    for u, v, w in edges:
        if ds.union(u, v):
            mst_weight += w
            mst_edges.append((u, v, w))

    return mst_weight, mst_edges


# Example
edges = [
    (0, 1, 10),
    (0, 2, 6),
    (0, 3, 5),
    (1, 3, 15),
    (2, 3, 4)
]

print(kruskal_mst(4, edges))
