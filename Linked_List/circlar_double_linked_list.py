class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class CircularDoublyLinkedList:
    def __init__(self):
        self.head = None

    # -------- INSERT OPERATIONS --------

    # Insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)

        if not self.head:
            new_node.next = new_node
            new_node.prev = new_node
            self.head = new_node
            return

        last = self.head.prev

        new_node.next = self.head
        new_node.prev = last

        last.next = new_node
        self.head.prev = new_node
        self.head = new_node

    # Insert at end
    def insert_at_end(self, data):
        new_node = Node(data)

        if not self.head:
            new_node.next = new_node
            new_node.prev = new_node
            self.head = new_node
            return

        last = self.head.prev

        new_node.next = self.head
        new_node.prev = last

        last.next = new_node
        self.head.prev = new_node

    # Insert after a given value
    def insert_after(self, prev_data, data):
        if not self.head:
            print("List is empty")
            return

        temp = self.head
        while True:
            if temp.data == prev_data:
                new_node = Node(data)

                new_node.next = temp.next
                new_node.prev = temp

                temp.next.prev = new_node
                temp.next = new_node
                return

            temp = temp.next
            if temp == self.head:
                break

        print("Value not found")

    # Insert at specific position (0-based)
    def insert_at_position(self, position, data):
        if position == 0:
            self.insert_at_beginning(data)
            return

        if not self.head:
            print("Position out of range")
            return

        temp = self.head
        for _ in range(position - 1):
            temp = temp.next
            if temp == self.head:
                print("Position out of range")
                return

        new_node = Node(data)

        new_node.next = temp.next
        new_node.prev = temp

        temp.next.prev = new_node
        temp.next = new_node

    # -------- DISPLAY / TRAVERSE --------

    def traverse(self):
        if not self.head:
            print("List is empty")
            return

        temp = self.head
        while True:
            print(temp.data, end=" <-> ")
            temp = temp.next
            if temp == self.head:
                break
        print("(head)")

    # -------- SEARCH / GET / SET --------

    def search(self, key):
        if not self.head:
            return -1

        temp = self.head
        index = 0
        while True:
            if temp.data == key:
                return index
            temp = temp.next
            index += 1
            if temp == self.head:
                break
        return -1

    def get(self, index):
        if not self.head:
            return "Index out of range"

        temp = self.head
        count = 0
        while True:
            if count == index:
                return temp.data
            temp = temp.next
            count += 1
            if temp == self.head:
                break
        return "Index out of range"

    def set(self, index, value):
        if not self.head:
            print("Index out of range")
            return

        temp = self.head
        count = 0
        while True:
            if count == index:
                temp.data = value
                return
            temp = temp.next
            count += 1
            if temp == self.head:
                break

        print("Index out of range")

    # -------- DELETE / REMOVE --------

    # Pop last element
    def pop(self):
        if not self.head:
            print("List is empty")
            return

        if self.head.next == self.head:
            self.head = None
            return

        last = self.head.prev
        second_last = last.prev

        second_last.next = self.head
        self.head.prev = second_last

    # Remove by value
    def remove(self, value):
        if not self.head:
            print("List is empty")
            return

        temp = self.head
        while True:
            if temp.data == value:
                if temp.next == temp:  # single node
                    self.head = None
                    return

                temp.prev.next = temp.next
                temp.next.prev = temp.prev

                if temp == self.head:
                    self.head = temp.next
                return

            temp = temp.next
            if temp == self.head:
                break

        print("Value not found")

    # Delete by index
    def delete(self, index):
        if not self.head:
            print("List is empty")
            return

        temp = self.head
        count = 0

        while True:
            if count == index:
                if temp.next == temp:
                    self.head = None
                    return

                temp.prev.next = temp.next
                temp.next.prev = temp.prev

                if temp == self.head:
                    self.head = temp.next
                return

            temp = temp.next
            count += 1
            if temp == self.head:
                break

        print("Index out of range")


# -------- EXAMPLE USAGE --------
cdll = CircularDoublyLinkedList()

cdll.insert_at_end(10)
cdll.insert_at_end(20)
cdll.insert_at_end(30)
cdll.insert_at_beginning(5)
cdll.insert_after(10, 15)
cdll.insert_at_position(2, 12)

cdll.traverse()

print("Search 30:", cdll.search(30))
print("Get index 3:", cdll.get(3))

cdll.set(3, 25)
cdll.traverse()

cdll.pop()
cdll.traverse()

cdll.remove(20)
cdll.traverse()

cdll.delete(1)
cdll.traverse()
