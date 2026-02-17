"""
SINGLE SOURCE SHORTEST PATH (SSSP) ALGORITHMS
--------------------------------------------
Included Algorithms:
1. BFS (Unweighted Graph)
2. 0-1 BFS (Weights = 0 or 1)
3. Dijkstra (Non-negative weights)
4. Bellman-Ford (Negative weights allowed)
5. SPFA (Optimized Bellman-Ford)

All algorithms return a dictionary:
node -> shortest distance from source
"""

from collections import deque, defaultdict
import heapq

INF = float('inf')

# --------------------------------------------------
# 1. BFS (Unweighted graph / all edges weight = 1)
# Time: O(V + E)
# --------------------------------------------------
def bfs_sssp(graph, source):
    dist = {v: INF for v in graph}
    dist[source] = 0

    queue = deque([source])

    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if dist[v] == INF:
                dist[v] = dist[u] + 1
                queue.append(v)

    return dist


# --------------------------------------------------
# 2. 0-1 BFS (Edge weights are only 0 or 1)
# Time: O(V + E)
# --------------------------------------------------
def zero_one_bfs(graph, source):
    dist = {v: INF for v in graph}
    dist[source] = 0

    dq = deque([source])

    while dq:
        u = dq.popleft()
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                if w == 0:
                    dq.appendleft(v)   # higher priority
                else:
                    dq.append(v)

    return dist


# --------------------------------------------------
# 3. Dijkstra Algorithm
# Works only with NON-NEGATIVE edge weights
# Time: O((V + E) log V)
# --------------------------------------------------
def dijkstra(graph, source):
    dist = {v: INF for v in graph}
    dist[source] = 0

    priority_queue = [(0, source)]

    while priority_queue:
        cur_dist, u = heapq.heappop(priority_queue)

        # Skip outdated entries
        if cur_dist > dist[u]:
            continue

        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(priority_queue, (dist[v], v))

    return dist


# --------------------------------------------------
# 4. Bellman-Ford Algorithm
# Handles NEGATIVE weights and detects negative cycles
# Time: O(V * E)
# --------------------------------------------------
def bellman_ford(vertices, edges, source):
    dist = {v: INF for v in vertices}
    dist[source] = 0

    # Relax all edges V-1 times
    for _ in range(len(vertices) - 1):
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    # Check for negative weight cycles
    for u, v, w in edges:
        if dist[u] != INF and dist[u] + w < dist[v]:
            raise ValueError("Negative weight cycle detected")

    return dist


# --------------------------------------------------
# 5. SPFA (Shortest Path Faster Algorithm)
# Optimized Bellman-Ford (Queue-based)
# Worst-case: O(V * E)
# --------------------------------------------------
def spfa(graph, source):
    dist = {v: INF for v in graph}
    in_queue = {v: False for v in graph}

    dist[source] = 0
    queue = deque([source])
    in_queue[source] = True

    while queue:
        u = queue.popleft()
        in_queue[u] = False

        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                if not in_queue[v]:
                    queue.append(v)
                    in_queue[v] = True

    return dist


# --------------------------------------------------
# EXAMPLE USAGE
# --------------------------------------------------
if __name__ == "__main__":

    # Unweighted graph for BFS
    bfs_graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }

    # Graph for 0-1 BFS
    zero_one_graph = {
        'A': [('B', 0), ('C', 1)],
        'B': [('D', 1)],
        'C': [('D', 0)],
        'D': []
    }

    # Graph for Dijkstra / SPFA
    weighted_graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('C', 2), ('D', 5)],
        'C': [('D', 1)],
        'D': []
    }

    # Graph for Bellman-Ford
    vertices = ['A', 'B', 'C', 'D']
    edges = [
        ('A', 'B', 1),
        ('B', 'C', -2),
        ('C', 'D', 1),
        ('A', 'D', 4)
    ]

    source = 'A'

    print("BFS:", bfs_sssp(bfs_graph, source))
    print("0-1 BFS:", zero_one_bfs(zero_one_graph, source))
    print("Dijkstra:", dijkstra(weighted_graph, source))
    print("Bellman-Ford:", bellman_ford(vertices, edges, source))
    print("SPFA:", spfa(weighted_graph, source))
