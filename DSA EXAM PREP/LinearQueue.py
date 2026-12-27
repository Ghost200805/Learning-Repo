class QueueNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinearQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    # Adding to the rear
    def enqueue(self, data):
        new_node = QueueNode(data)
        if not self.rear:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node

    # Removing from the front
    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        val = self.front.data
        self.front = self.front.next
        if not self.front:
            self.rear = None
        return val

    # Reversing queue order
    def reverse(self):
        prev = None
        curr = self.front
        self.rear = self.front
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        self.front = prev

    # Displaying from front to rear
    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return
        curr = self.front
        while curr:
            print(curr.data,end=" -> ")
            curr = curr.next


q = LinearQueue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.dequeue()
q.display()
print()
q.reverse()
q.display()