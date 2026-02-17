import heapq
from collections import deque

# =========================================================
# ======================= AVL TREE ========================
# =========================================================

class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def insert(self, root, key):
        if not root:
            return AVLNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        root.height = 1 + max(self.height(root.left), self.height(root.right))
        balance = self.balance(root)

        # LL
        if balance > 1 and key < root.left.key:
            return self.right_rotate(root)

        # RR
        if balance < -1 and key > root.right.key:
            return self.left_rotate(root)

        # LR
        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # RL
        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def left_rotate(self, z):
        y = z.right
        T2 = y.left
        y.left = z
        z.right = T2
        z.height = 1 + max(self.height(z.left), self.height(z.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))
        return y

    def right_rotate(self, z):
        y = z.left
        T3 = y.right
        y.right = z
        z.left = T3
        z.height = 1 + max(self.height(z.left), self.height(z.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))
        return y

    def height(self, root):
        return root.height if root else 0

    def balance(self, root):
        return self.height(root.left) - self.height(root.right) if root else 0

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.key, end=" ")
            self.inorder(root.right)


# =========================================================
# ========================= HEAP ==========================
# =========================================================

class Heap:
    def __init__(self):
        self.min_heap = []
        self.max_heap = []

    # Min Heap
    def min_push(self, x):
        heapq.heappush(self.min_heap, x)

    def min_pop(self):
        return heapq.heappop(self.min_heap) if self.min_heap else None

    # Max Heap
    def max_push(self, x):
        heapq.heappush(self.max_heap, -x)

    def max_pop(self):
        return -heapq.heappop(self.max_heap) if self.max_heap else None


# =========================================================
# ========================== TRIE =========================
# =========================================================

class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.end = True

    def search(self, word):
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                return False
            cur = cur.children[ch]
        return cur.end

    def starts_with(self, prefix):
        cur = self.root
        for ch in prefix:
            if ch not in cur.children:
                return False
            cur = cur.children[ch]
        return True


# =========================================================
# ====================== DEMO / MAIN ======================
# =========================================================

if __name__ == "__main__":

    print("\n===== AVL TREE =====")
    avl = AVLTree()
    root = None
    for v in [10, 20, 30, 40, 50, 25]:
        root = avl.insert(root, v)
    print("Inorder Traversal:")
    avl.inorder(root)

    print("\n\n===== HEAP =====")
    h = Heap()
    for v in [10, 5, 20, 3]:
        h.min_push(v)
        h.max_push(v)

    print("Min Heap Pop:", h.min_pop())
    print("Max Heap Pop:", h.max_pop())

    print("\n===== TRIE =====")
    t = Trie()
    t.insert("apple")
    t.insert("app")
    t.insert("bat")

    print("Search 'apple':", t.search("apple"))
    print("Search 'app':", t.search("app"))
    print("Search 'ap':", t.search("ap"))
    print("Prefix 'ap':", t.starts_with("ap"))
