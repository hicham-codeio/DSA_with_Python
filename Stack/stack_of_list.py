class Stack:
    def __init__(self, capacity):
        self.capacity = capacity        # maximum size of stack
        self.stack = [None] * capacity  # array implementation
        self.top = -1                   # indicates empty stack

    # -------- BASIC OPERATIONS --------

    # Check if stack is empty
    def is_empty(self):
        return self.top == -1

    # Check if stack is full
    def is_full(self):
        return self.top == self.capacity - 1

    # Push element onto stack
    def push(self, data):
        if self.is_full():
            print("Stack Overflow")
            return

        self.top += 1
        self.stack[self.top] = data
        print(f"Pushed {data}")

    # Pop element from stack
    def pop(self):
        if self.is_empty():
            print("Stack Underflow")
            return None

        data = self.stack[self.top]
        self.stack[self.top] = None
        self.top -= 1
        print(f"Popped {data}")
        return data

    # Peek top element
    def peek(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        return self.stack[self.top]

    # Get current size
    def size(self):
        return self.top + 1

    # Display stack
    def display(self):
        if self.is_empty():
            print("Stack is empty")
            return

        print("Stack (top -> bottom):")
        for i in range(self.top, -1, -1):
            print(self.stack[i])

    # -------- EXTRA STACK CONCEPTS --------

    # Clear stack
    def clear(self):
        self.stack = [None] * self.capacity
        self.top = -1
        print("Stack cleared")


# -------- EXAMPLE USAGE --------
s = Stack(5)

s.push(10)
s.push(20)
s.push(30)

s.display()

print("Top element:", s.peek())
print("Stack size:", s.size())

s.pop()
s.display()

s.pop()
s.pop()
s.pop()  # Underflow case

s.push(40)
s.push(50)
s.push(60)
s.push(70)
s.push(80)
s.push(90)  # Overflow case

s.display()
