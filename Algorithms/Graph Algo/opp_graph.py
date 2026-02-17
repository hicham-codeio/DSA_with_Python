# ==========================================
# Graph Operations (Adjacency List)
# ==========================================

class Graph:
    def __init__(self, directed=False):
        self.graph = {}
        self.directed = directed

    # ---------- Add Operations ----------
    def add_vertex(self, v):
        if v not in self.graph:
            self.graph[v] = []

    def add_edge(self, u, v, weight=None):
        self.add_vertex(u)
        self.add_vertex(v)
        self.graph[u].append((v, weight))
        if not self.directed:
            self.graph[v].append((u, weight))

    # ---------- Remove Operations ----------
    def remove_edge(self, u, v):
        if u in self.graph:
            self.graph[u] = [(x, w) for x, w in self.graph[u] if x != v]
        if not self.directed and v in self.graph:
            self.graph[v] = [(x, w) for x, w in self.graph[v] if x != u]

    def remove_vertex(self, v):
        if v in self.graph:
            del self.graph[v]
        for u in self.graph:
            self.graph[u] = [(x, w) for x, w in self.graph[u] if x != v]

    # ---------- Update Operations ----------
    def update_edge_weight(self, u, v, new_weight):
        if u in self.graph:
            for i, (x, w) in enumerate(self.graph[u]):
                if x == v:
                    self.graph[u][i] = (v, new_weight)
        if not self.directed and v in self.graph:
            for i, (x, w) in enumerate(self.graph[v]):
                if x == u:
                    self.graph[v][i] = (u, new_weight)

    # ---------- Check Operations ----------
    def has_vertex(self, v):
        return v in self.graph

    def has_edge(self, u, v):
        return any(x == v for x, _ in self.graph.get(u, []))

    def degree(self, v):
        return len(self.graph.get(v, []))

    # ---------- Get Operations ----------
    def get_vertices(self):
        return list(self.graph.keys())

    def get_edges(self):
        edges = []
        for u in self.graph:
            for v, w in self.graph[u]:
                if self.directed or (v, u, w) not in edges:
                    edges.append((u, v, w))
        return edges

    def neighbors(self, v):
        return self.graph.get(v, [])

    # ---------- Display ----------
    def display(self):
        for v in self.graph:
            print(f"{v} -> {self.graph[v]}")


# ==========================================
# Example Usage
# ==========================================

g = Graph(directed=False)

g.add_vertex("A")
g.add_vertex("B")
g.add_edge("A", "B", 5)
g.add_edge("A", "C", 2)

g.display()

print("Vertices:", g.get_vertices())
print("Edges:", g.get_edges())
print("Has edge A-B:", g.has_edge("A", "B"))
print("Degree of A:", g.degree("A"))

g.update_edge_weight("A", "B", 10)
g.remove_edge("A", "C")
g.remove_vertex("B")

print("\nAfter updates:")
g.display()
