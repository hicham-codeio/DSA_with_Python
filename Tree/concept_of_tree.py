from collections import deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # -------- INSERT --------
    def insert(self, data):
        self.root = self._insert(self.root, data)

    def _insert(self, root, data):
        if not root:
            return Node(data)
        if data < root.data:
            root.left = self._insert(root.left, data)
        else:
            root.right = self._insert(root.right, data)
        return root

    # -------- SEARCH --------
    def search(self, data):
        return self._search(self.root, data)

    def _search(self, root, data):
        if not root or root.data == data:
            return root
        if data < root.data:
            return self._search(root.left, data)
        return self._search(root.right, data)

    # -------- DELETE --------
    def delete(self, data):
        self.root = self._delete(self.root, data)

    def _delete(self, root, data):
        if not root:
            return root

        if data < root.data:
            root.left = self._delete(root.left, data)
        elif data > root.data:
            root.right = self._delete(root.right, data)
        else:
            # Case 1 & 2
            if not root.left:
                return root.right
            if not root.right:
                return root.left

            # Case 3: Inorder successor
            temp = self._find_min_node(root.right)
            root.data = temp.data
            root.right = self._delete(root.right, temp.data)

        return root

    # -------- MIN & MAX --------
    def find_min(self):
        node = self._find_min_node(self.root)
        return node.data if node else None

    def _find_min_node(self, root):
        while root and root.left:
            root = root.left
        return root

    def find_max(self):
        root = self.root
        while root and root.right:
            root = root.right
        return root.data if root else None

    # -------- TRAVERSALS --------
    def inorder(self):
        self._inorder(self.root)
        print()

    def _inorder(self, root):
        if root:
            self._inorder(root.left)
            print(root.data, end=" ")
            self._inorder(root.right)

    def preorder(self):
        self._preorder(self.root)
        print()

    def _preorder(self, root):
        if root:
            print(root.data, end=" ")
            self._preorder(root.left)
            self._preorder(root.right)

    def postorder(self):
        self._postorder(self.root)
        print()

    def _postorder(self, root):
        if root:
            self._postorder(root.left)
            self._postorder(root.right)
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
        print()

    # -------- HEIGHT --------
    def height(self):
        return self._height(self.root)

    def _height(self, root):
        if not root:
            return -1
        return 1 + max(self._height(root.left), self._height(root.right))

    # -------- COUNT NODES --------
    def count_nodes(self):
        return self._count_nodes(self.root)

    def _count_nodes(self, root):
        if not root:
            return 0
        return 1 + self._count_nodes(root.left) + self._count_nodes(root.right)

    # -------- COUNT LEAF NODES --------
    def count_leaves(self):
        return self._count_leaves(self.root)

    def _count_leaves(self, root):
        if not root:
            return 0
        if not root.left and not root.right:
            return 1
        return self._count_leaves(root.left) + self._count_leaves(root.right)

    # -------- MIRROR TREE --------
    def mirror(self):
        self._mirror(self.root)

    def _mirror(self, root):
        if root:
            root.left, root.right = root.right, root.left
            self._mirror(root.left)
            self._mirror(root.right)



bst = BinarySearchTree()

values = [50, 30, 20, 40, 70, 60, 80]
for v in values:
    bst.insert(v)

print("Inorder:")
bst.inorder()

print("Preorder:")
bst.preorder()

print("Postorder:")
bst.postorder()

print("Level Order:")
bst.level_order()

print("Search 40:", bst.search(40) is not None)
print("Min:", bst.find_min())
print("Max:", bst.find_max())

print("Height:", bst.height())
print("Total Nodes:", bst.count_nodes())
print("Leaf Nodes:", bst.count_leaves())

bst.delete(20)
print("After deleting 20:")
bst.inorder()

bst.mirror()
print("After mirror:")
bst.inorder()
