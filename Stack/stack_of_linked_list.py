class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None   # top of stack (head)
        self.size = 0

    # -------- BASIC OPERATIONS --------

    # Check if stack is empty
    def is_empty(self):
        return self.top is None

    # Push element onto stack
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1
        print(f"Pushed {data}")

    # Pop element from stack
    def pop(self):
        if self.is_empty():
            print("Stack Underflow")
            return None

        popped_data = self.top.data
        self.top = self.top.next
        self.size -= 1
        print(f"Popped {popped_data}")
        return popped_data

    # Peek top element
    def peek(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        return self.top.data

    # Get stack size
    def get_size(self):
        return self.size

    # Display stack
    def display(self):
        if self.is_empty():
            print("Stack is empty")
            return

        print("Stack (top -> bottom):")
        temp = self.top
        while temp:
            print(temp.data)
            temp = temp.next

    # Clear stack
    def clear(self):
        self.top = None
        self.size = 0
        print("Stack cleared")


# -------- EXAMPLE USAGE --------
s = Stack()

s.push(10)
s.push(20)
s.push(30)

s.display()

print("Top element:", s.peek())
print("Stack size:", s.get_size())

s.pop()
s.display()

s.pop()
s.pop()
s.pop()  # Underflow case

s.push(40)
s.push(50)

s.display()
