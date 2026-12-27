class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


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

    # Reversing stack using a queue
    def reverse(self):
        q = Queue()
        while not self.is_empty():
            q.enqueue(self.pop())
        while not q.is_empty():
            self.push(q.dequeue())

    def display(self):
        if self.is_empty():
            print("Stack is empty")
            return
        curr = self.top
        parts = []
        while curr:
            parts.append(str(curr.data))
            curr = curr.next
        print(" -> ".join(parts) + " -> None")


st = Stack()
st.push(10)
st.push(20)
st.push(30)
st.push(40)
print("Original stack:")
st.display()
st.reverse()
print("Reversed stack:")
st.display()