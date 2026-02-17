class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # -------- INSERT OPERATIONS --------

    # Insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)

        if self.head:
            self.head.prev = new_node
            new_node.next = self.head

        self.head = new_node

    # Insert at end
    def insert_at_end(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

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
        new_node.prev = temp

        if temp.next:
            temp.next.prev = new_node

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

        if not temp:
            print("Position out of range")
            return

        new_node = Node(data)
        new_node.next = temp.next
        new_node.prev = temp

        if temp.next:
            temp.next.prev = new_node

        temp.next = new_node

    # -------- DISPLAY / TRAVERSE --------

    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" <-> ")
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
        while temp.next:
            temp = temp.next

        temp.prev.next = None

    # Remove by value
    def remove(self, value):
        temp = self.head

        while temp:
            if temp.data == value:
                if temp.prev:
                    temp.prev.next = temp.next
                else:
                    self.head = temp.next

                if temp.next:
                    temp.next.prev = temp.prev
                return
            temp = temp.next

        print("Value not found")

    # Delete by index
    def delete(self, index):
        if not self.head:
            print("List is empty")
            return

        temp = self.head
        count = 0

        while temp:
            if count == index:
                if temp.prev:
                    temp.prev.next = temp.next
                else:
                    self.head = temp.next

                if temp.next:
                    temp.next.prev = temp.prev
                return

            temp = temp.next
            count += 1

        print("Index out of range")


# -------- EXAMPLE USAGE --------
dll = DoublyLinkedList()

dll.insert_at_end(10)
dll.insert_at_end(20)
dll.insert_at_end(30)
dll.insert_at_beginning(5)
dll.insert_after(10, 15)
dll.insert_at_position(2, 12)

dll.traverse()

print("Search 30:", dll.search(30))
print("Get index 3:", dll.get(3))

dll.set(3, 25)
dll.traverse()

dll.pop()
dll.traverse()

dll.remove(20)
dll.traverse()

dll.delete(1)
dll.traverse()
