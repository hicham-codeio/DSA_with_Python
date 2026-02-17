from collections import deque, defaultdict

def topo_sort_kahn(graph):
    in_degree = defaultdict(int)

    # Initialize in-degrees
    for u in graph:
        for v in graph[u]:
            in_degree[v] += 1

    # Queue nodes with in-degree 0
    queue = deque([u for u in graph if in_degree[u] == 0])
    topo_order = []

    while queue:
        node = queue.popleft()
        topo_order.append(node)

        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # Check for cycle
    if len(topo_order) != len(graph):
        raise ValueError("Graph contains a cycle")

    return topo_order


def topo_sort_dfs(graph):
    visited = set()
    stack = []

    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)
        stack.append(node)

    for node in graph:
        if node not in visited:
            dfs(node)

    return stack[::-1]


graph = {
    'A': ['C'],
    'B': ['C', 'D'],
    'C': ['E'],
    'D': ['F'],
    'E': ['H', 'F'],
    'F': ['G'],
    'G': [],
    'H': []
}

print("Kahn:", topo_sort_kahn(graph))
print("DFS:", topo_sort_dfs(graph))
