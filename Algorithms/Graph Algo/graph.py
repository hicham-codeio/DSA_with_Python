# ==================================
# Graph Algorithms in Python
# ==================================

from collections import deque
import heapq


# ---------- Graph Representation ----------
class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, w=1, directed=False):
        self.graph.setdefault(u, []).append((v, w))
        if not directed:
            self.graph.setdefault(v, []).append((u, w))


# ---------- BFS ----------
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor, _ in graph.graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


# ---------- DFS ----------
def dfs(graph, start):
    visited = set()
    order = []

    def dfs_helper(v):
        visited.add(v)
        order.append(v)
        for neighbor, _ in graph.graph.get(v, []):
            if neighbor not in visited:
                dfs_helper(neighbor)

    dfs_helper(start)
    return order


# ---------- Dijkstra ----------
def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph.graph}
    distances[start] = 0
    pq = [(0, start)]

    while pq:
        dist, node = heapq.heappop(pq)
        if dist > distances[node]:
            continue
        for neighbor, weight in graph.graph[node]:
            new_dist = dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))
    return distances


# ---------- Bellman-Ford ----------
def bellman_ford(graph, start):
    distances = {node: float('inf') for node in graph.graph}
    distances[start] = 0

    for _ in range(len(graph.graph) - 1):
        for u in graph.graph:
            for v, w in graph.graph[u]:
                if distances[u] + w < distances[v]:
                    distances[v] = distances[u] + w
    return distances


# ---------- Floyd-Warshall ----------
def floyd_warshall(graph):
    nodes = list(graph.graph.keys())
    dist = {i: {j: float('inf') for j in nodes} for i in nodes}

    for node in nodes:
        dist[node][node] = 0

    for u in graph.graph:
        for v, w in graph.graph[u]:
            dist[u][v] = w

    for k in nodes:
        for i in nodes:
            for j in nodes:
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


# ---------- Topological Sort ----------
def topological_sort(graph):
    indegree = {u: 0 for u in graph.graph}
    for u in graph.graph:
        for v, _ in graph.graph[u]:
            indegree[v] += 1

    queue = deque([u for u in indegree if indegree[u] == 0])
    order = []

    while queue:
        u = queue.popleft()
        order.append(u)
        for v, _ in graph.graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    return order


# ---------- Example Usage ----------
g = Graph()
g.add_edge('A', 'B', 1)
g.add_edge('A', 'C', 4)
g.add_edge('B', 'C', 2)
g.add_edge('B', 'D', 5)
g.add_edge('C', 'D', 1)

print("BFS:", bfs(g, 'A'))
print("DFS:", dfs(g, 'A'))
print("Dijkstra:", dijkstra(g, 'A'))
print("Bellman-Ford:", bellman_ford(g, 'A'))
print("Floyd-Warshall:", floyd_warshall(g))
