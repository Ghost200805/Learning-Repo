class CQueueNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    # Adding to rear and linking back to front
    def enqueue(self, data):
        new_node = CQueueNode(data)
        if not self.rear:
            self.front = self.rear = new_node
            self.rear.next = self.front
            return
        self.rear.next = new_node
        self.rear = new_node
        self.rear.next = self.front

    # Removing from front
    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        val = self.front.data
        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.front = self.front.next
            self.rear.next = self.front
        return val

    # Reversing circular queue
    def reverse(self):
        if not self.front or self.front == self.rear:
            return
        prev = self.rear
        curr = self.front
        start = self.front
        while True:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
            if curr == start:
                break
        self.front, self.rear = self.rear, self.front

    # Displaying once around the circular queue
    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return
        curr = self.front
        while True:
            print(curr.data,end=" -> ")
            curr = curr.next
            if curr == self.front:
                break


cq = CircularQueue()
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue(40)
cq.dequeue()
cq.display()
print()
cq.reverse()
cq.display()