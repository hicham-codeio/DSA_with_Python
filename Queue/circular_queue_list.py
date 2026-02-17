class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1

    # -------- BASIC OPERATIONS --------

    # Check if queue is empty
    def is_empty(self):
        return self.front == -1

    # Check if queue is full
    def is_full(self):
        return (self.rear + 1) % self.capacity == self.front

    # Enqueue (Insert)
    def enqueue(self, data):
        if self.is_full():
            print("Queue Overflow")
            return

        if self.is_empty():
            self.front = 0

        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = data
        print(f"Enqueued {data}")

    # Dequeue (Delete)
    def dequeue(self):
        if self.is_empty():
            print("Queue Underflow")
            return None

        data = self.queue[self.front]
        self.queue[self.front] = None

        # Only one element
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity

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
        if self.is_empty():
            return 0
        return (self.rear - self.front + self.capacity) % self.capacity + 1

    # Display queue
    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return

        print("Queue (front -> rear):")
        i = self.front
        while True:
            print(self.queue[i], end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.capacity
        print()

    # Clear queue
    def clear(self):
        self.queue = [None] * self.capacity
        self.front = -1
        self.rear = -1
        print("Queue cleared")
