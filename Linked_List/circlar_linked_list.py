class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    # -------- INSERT OPERATIONS --------

    # Insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            new_node.next = new_node
            return

        temp = self.head
        while temp.next != self.head:
            temp = temp.next

        new_node.next = self.head
        temp.next = new_node
        self.head = new_node

    # Insert at end
    def insert_at_end(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            new_node.next = new_node
            return

        temp = self.head
        while temp.next != self.head:
            temp = temp.next

        temp.next = new_node
        new_node.next = self.head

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
        temp.next = new_node

    # -------- DISPLAY / TRAVERSE --------

    def traverse(self):
        if not self.head:
            print("List is empty")
            return

        temp = self.head
        while True:
            print(temp.data, end=" -> ")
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

        temp = self.head
        while temp.next.next != self.head:
            temp = temp.next

        temp.next = self.head

    # Remove by value
    def remove(self, value):
        if not self.head:
            print("List is empty")
            return

        # Removing head
        if self.head.data == value:
            if self.head.next == self.head:
                self.head = None
                return

            temp = self.head
            while temp.next != self.head:
                temp = temp.next

            temp.next = self.head.next
            self.head = self.head.next
            return

        prev = self.head
        curr = self.head.next

        while curr != self.head:
            if curr.data == value:
                prev.next = curr.next
                return
            prev = curr
            curr = curr.next

        print("Value not found")

    # Delete by index
    def delete(self, index):
        if not self.head:
            print("List is empty")
            return

        if index == 0:
            self.remove(self.head.data)
            return

        prev = self.head
        curr = self.head.next
        count = 1

        while curr != self.head:
            if count == index:
                prev.next = curr.next
                return
            prev = curr
            curr = curr.next
            count += 1

        print("Index out of range")


# -------- EXAMPLE USAGE --------
cll = CircularLinkedList()

cll.insert_at_end(10)
cll.insert_at_end(20)
cll.insert_at_end(30)
cll.insert_at_beginning(5)
cll.insert_after(10, 15)
cll.insert_at_position(2, 12)

cll.traverse()

print("Search 30:", cll.search(30))
print("Get index 3:", cll.get(3))

cll.set(3, 25)
cll.traverse()

cll.pop()
cll.traverse()

cll.remove(20)
cll.traverse()

cll.delete(1)
cll.traverse()
