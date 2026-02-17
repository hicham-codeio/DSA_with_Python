class Queue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = 0
        self.rear = -1
        self.count = 0

    # -------- BASIC OPERATIONS --------

    # Check if queue is empty
    def is_empty(self):
        return self.count == 0

    # Check if queue is full
    def is_full(self):
        return self.count == self.capacity

    # Enqueue (Insert)
    def enqueue(self, data):
        if self.is_full():
            print("Queue Overflow")
            return

        self.rear += 1
        self.queue[self.rear] = data
        self.count += 1
        print(f"Enqueued {data}")

    # Dequeue (Delete)
    def dequeue(self):
        if self.is_empty():
            print("Queue Underflow")
            return None

        data = self.queue[self.front]
        self.queue[self.front] = None
        self.front += 1
        self.count -= 1
        print(f"Dequeued {data}")
        return data

    # Peek (Front element)
    def peek(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        return self.queue[self.front]

    # Get queue size
    def size(self):
        return self.count

    # Display queue
    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return

        print("Queue (front -> rear):")
        for i in range(self.front, self.rear + 1):
            if self.queue[i] is not None:
                print(self.queue[i], end=" ")
        print()

    # Clear queue
    def clear(self):
        self.queue = [None] * self.capacity
        self.front = 0
        self.rear = -1
        self.count = 0
        print("Queue cleared")
