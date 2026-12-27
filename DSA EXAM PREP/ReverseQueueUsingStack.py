class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.is_empty():
            return None
        val = self.top.data
        self.top = self.top.next
        return val


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        new_node = Node(data)
        if not self.rear:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node

    def dequeue(self):
        if self.is_empty():
            return None
        val = self.front.data
        self.front = self.front.next
        if not self.front:
            self.rear = None
        return val

    # Reversing queue using a stack
    def reverse(self):
        st = Stack()
        while not self.is_empty():
            st.push(self.dequeue())
        while not st.is_empty():
            self.enqueue(st.pop())

    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return
        curr = self.front
        parts = []
        while curr:
            parts.append(str(curr.data))
            curr = curr.next
        print(" -> ".join(parts) + " -> None")


q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
print("Original queue:")
q.display()
q.reverse()
print("Reversed queue:")
q.display()