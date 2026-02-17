from collections import deque

# ================= NODE CLASS =================
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# ================= BINARY TREE CLASS =================
class BinaryTree:
    def __init__(self):
        self.root = None

    # -------- INSERT (LEVEL ORDER) --------
    def insert(self, data):
        new_node = Node(data)
        if not self.root:
            self.root = new_node
            return

        q = deque([self.root])
        while q:
            temp = q.popleft()

            if not temp.left:
                temp.left = new_node
                return
            else:
                q.append(temp.left)

            if not temp.right:
                temp.right = new_node
                return
            else:
                q.append(temp.right)

    # -------- TRAVERSALS --------
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    def preorder(self, root):
        if root:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    def postorder(self, root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")

    def level_order(self):
        if not self.root:
            return

        q = deque([self.root])
        while q:
            node = q.popleft()
            print(node.data, end=" ")

            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

    # -------- HEIGHT --------
    def height(self, root):
        if not root:
            return -1
        return 1 + max(self.height(root.left), self.height(root.right))

    # -------- COUNT TOTAL NODES --------
    def count_nodes(self, root):
        if not root:
            return 0
        return 1 + self.count_nodes(root.left) + self.count_nodes(root.right)

    # -------- COUNT LEAF NODES --------
    def count_leaves(self, root):
        if not root:
            return 0
        if not root.left and not root.right:
            return 1
        return self.count_leaves(root.left) + self.count_leaves(root.right)

    # -------- COUNT INTERNAL NODES --------
    def count_internal(self, root):
        if not root or (not root.left and not root.right):
            return 0
        return 1 + self.count_internal(root.left) + self.count_internal(root.right)

    # -------- SEARCH --------
    def search(self, root, key):
        if not root:
            return False
        if root.data == key:
            return True
        return self.search(root.left, key) or self.search(root.right, key)

    # -------- MIRROR TREE --------
    def mirror(self, root):
        if root:
            root.left, root.right = root.right, root.left
            self.mirror(root.left)
            self.mirror(root.right)

    # -------- CHECK IDENTICAL TREES --------
    def is_identical(self, r1, r2):
        if not r1 and not r2:
            return True
        if r1 and r2:
            return (r1.data == r2.data and
                    self.is_identical(r1.left, r2.left) and
                    self.is_identical(r1.right, r2.right))
        return False


# ================= MAIN / DEMO =================
if __name__ == "__main__":
    bt = BinaryTree()

    # Insert nodes
    for val in [1, 2, 3, 4, 5, 6, 7]:
        bt.insert(val)

    print("Inorder Traversal:")
    bt.inorder(bt.root)

    print("\nPreorder Traversal:")
    bt.preorder(bt.root)

    print("\nPostorder Traversal:")
    bt.postorder(bt.root)

    print("\nLevel Order Traversal:")
    bt.level_order()

    print("\nHeight of Tree:", bt.height(bt.root))
    print("Total Nodes:", bt.count_nodes(bt.root))
    print("Leaf Nodes:", bt.count_leaves(bt.root))
    print("Internal Nodes:", bt.count_internal(bt.root))

    print("Search 5:", bt.search(bt.root, 5))
    print("Search 10:", bt.search(bt.root, 10))

    bt.mirror(bt.root)
    print("Inorder after Mirror:")
    bt.inorder(bt.root)
