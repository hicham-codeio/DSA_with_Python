class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None   # front of queue
        self.rear = None    # rear of queue
        self.count = 0

    # -------- BASIC OPERATIONS --------

    # Check if queue is empty
    def is_empty(self):
        return self.front is None

    # Enqueue (Insert at rear)
    def enqueue(self, data):
        new_node = Node(data)

        if self.is_empty():
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

        self.count += 1
        print(f"Enqueued {data}")

    # Dequeue (Remove from front)
    def dequeue(self):
        if self.is_empty():
            print("Queue Underflow")
            return None

        removed_data = self.front.data
        self.front = self.front.next
        self.count -= 1

        if self.front is None:  # queue became empty
            self.rear = None

        print(f"Dequeued {removed_data}")
        return removed_data

    # Peek (Front element)
    def peek(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        return self.front.data

    # Get queue size
    def size(self):
        return self.count

    # Display queue
    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return

        print("Queue (front -> rear):")
        temp = self.front
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()

    # Clear queue
    def clear(self):
        self.front = None
        self.rear = None
        self.count = 0
        print("Queue cleared")
