class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # -------- INSERT OPERATIONS --------

    # Insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at end / append
    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    # Insert after a given value
    def insert_after(self, prev_data, data):
        temp = self.head
        while temp and temp.data != prev_data:
            temp = temp.next
        if not temp:
            print("Value not found")
            return
        new_node = Node(data)
        new_node.next = temp.next
        temp.next = new_node

    # Insert at a specific position (0-based)
    def insert_at_position(self, position, data):
        if position == 0:
            self.insert_at_beginning(data)
            return
        temp = self.head
        for _ in range(position - 1):
            if not temp:
                print("Position out of range")
                return
            temp = temp.next
        new_node = Node(data)
        new_node.next = temp.next
        temp.next = new_node

    # -------- DISPLAY / TRAVERSE --------

    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

    # -------- SEARCH / GET / SET --------

    def search(self, key):
        temp = self.head
        index = 0
        while temp:
            if temp.data == key:
                return index
            temp = temp.next
            index += 1
        return -1

    def get(self, index):
        temp = self.head
        count = 0
        while temp:
            if count == index:
                return temp.data
            temp = temp.next
            count += 1
        return "Index out of range"

    def set(self, index, value):
        temp = self.head
        count = 0
        while temp:
            if count == index:
                temp.data = value
                return
            temp = temp.next
            count += 1
        print("Index out of range")

    # -------- DELETE / REMOVE --------

    # Pop last element
    def pop(self):
        if not self.head:
            print("List is empty")
            return
        if not self.head.next:
            self.head = None
            return
        temp = self.head
        while temp.next.next:
            temp = temp.next
        temp.next = None

    # Remove by value
    def remove(self, value):
        temp = self.head
        if temp and temp.data == value:
            self.head = temp.next
            return
        while temp and temp.next:
            if temp.next.data == value:
                temp.next = temp.next.next
                return
            temp = temp.next
        print("Value not found")

    # Delete by index
    def delete(self, index):
        if not self.head:
            print("List is empty")
            return
        if index == 0:
            self.head = self.head.next
            return
        temp = self.head
        for _ in range(index - 1):
            if not temp.next:
                print("Index out of range")
                return
            temp = temp.next
        temp.next = temp.next.next


# -------- EXAMPLE USAGE --------
ll = LinkedList()

ll.insert_at_end(10)
ll.insert_at_end(20)
ll.insert_at_end(30)
ll.insert_at_beginning(5)
ll.insert_after(10, 15)
ll.insert_at_position(2, 12)

ll.traverse()

print("Search 30:", ll.search(30))
print("Get index 3:", ll.get(3))

ll.set(3, 25)
ll.traverse()

ll.pop()
ll.traverse()

ll.remove(20)
ll.traverse()

ll.delete(1)
ll.traverse()
