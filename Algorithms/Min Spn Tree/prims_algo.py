import heapq

#Prim’s Algorithm (Min Heap)
def prim_mst_heap(graph, start=0):
    visited = set()
    min_heap = [(0, start)]
    mst_weight = 0
    mst_edges = []

    while min_heap:
        w, u = heapq.heappop(min_heap)

        if u in visited:
            continue

        visited.add(u)
        mst_weight += w

        for v, weight in graph[u]:
            if v not in visited:
                heapq.heappush(min_heap, (weight, v))
                mst_edges.append((u, v, weight))

    return mst_weight, mst_edges


# Example
graph = {
    0: [(1, 10), (2, 6), (3, 5)],
    1: [(0, 10), (3, 15)],
    2: [(0, 6), (3, 4)],
    3: [(0, 5), (1, 15), (2, 4)]
}

print(prim_mst_heap(graph))

#Prim’s Algorithm (Adjacency Matrix)
def prim_mst_matrix(graph):
    INF = float('inf')
    n = len(graph)

    key = [INF] * n
    parent = [-1] * n
    in_mst = [False] * n

    key[0] = 0
    total_weight = 0

    for _ in range(n):
        u = min((i for i in range(n) if not in_mst[i]), key=lambda x: key[x])
        in_mst[u] = True
        total_weight += key[u]

        for v in range(n):
            if graph[u][v] < key[v] and not in_mst[v]:
                key[v] = graph[u][v]
                parent[v] = u

    mst_edges = [(parent[i], i, graph[i][parent[i]]) for i in range(1, n)]
    return total_weight, mst_edges


# Example
INF = float('inf')
matrix = [
    [0, 10, 6, 5],
    [10, 0, INF, 15],
    [6, INF, 0, 4],
    [5, 15, 4, 0]
]

print(prim_mst_matrix(matrix))
