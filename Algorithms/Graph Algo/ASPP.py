"""
FLOYD–WARSHALL ALGORITHM
-----------------------
All-Pairs Shortest Path Algorithm

- Works with negative edge weights
- Detects negative cycles
- Uses dynamic programming
"""

INF = float('inf')

def floyd_warshall(graph):
    """
    graph: adjacency matrix
           graph[i][j] = weight from i to j
           graph[i][j] = INF if no edge
    returns: distance matrix
    """

    n = len(graph)

    # Copy graph to distance matrix
    dist = [row[:] for row in graph]

    # Main Floyd–Warshall logic
    for k in range(n):          # intermediate vertex
        for i in range(n):      # source vertex
            for j in range(n):  # destination vertex
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    # Negative cycle detection
    for i in range(n):
        if dist[i][i] < 0:
            raise ValueError("Negative weight cycle detected")

    return dist


# --------------------------------------------------
# Example Usage
# --------------------------------------------------
if __name__ == "__main__":

    graph = [
        [0,    3,   INF, 5],
        [2,    0,   INF, 4],
        [INF,  1,   0,   INF],
        [INF,  INF, 2,   0]
    ]

    result = floyd_warshall(graph)

    print("All-Pairs Shortest Path Matrix:")
    for row in result:
        print(row)
