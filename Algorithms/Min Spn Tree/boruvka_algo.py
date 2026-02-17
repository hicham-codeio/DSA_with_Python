from disjoint_set import DisjointSet

def boruvka_mst(n, edges):
    ds = DisjointSet(n)
    mst_weight = 0
    mst_edges = []
    components = n

    while components > 1:
        cheapest = [-1] * n

        for u, v, w in edges:
            ru = ds.find(u)
            rv = ds.find(v)

            if ru != rv:
                if cheapest[ru] == -1 or cheapest[ru][2] > w:
                    cheapest[ru] = (u, v, w)
                if cheapest[rv] == -1 or cheapest[rv][2] > w:
                    cheapest[rv] = (u, v, w)

        for edge in cheapest:
            if edge != -1:
                u, v, w = edge
                if ds.union(u, v):
                    mst_weight += w
                    mst_edges.append(edge)
                    components -= 1

    return mst_weight, mst_edges


# Example
edges = [
    (0, 1, 10),
    (0, 2, 6),
    (0, 3, 5),
    (1, 3, 15),
    (2, 3, 4)
]

print(boruvka_mst(4, edges))
