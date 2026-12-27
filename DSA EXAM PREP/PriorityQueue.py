class PriorityNode:
    def __init__(self, data, priority):
        self.data = data
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None

    def is_empty(self):
        return self.front is None

    # Inserting sorted by priority (lower number = higher priority)
    def enqueue(self, data, priority):
        new_node = PriorityNode(data, priority)
        if self.is_empty() or priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node
            return
        curr = self.front
        while curr.next and curr.next.priority <= priority:
            curr = curr.next
        new_node.next = curr.next
        curr.next = new_node

    # Removing highest-priority item at front
    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        val = self.front.data
        self.front = self.front.next
        return val

    # Displaying items and their priorities
    def display(self):
        if self.is_empty():
            print("Queue is Empty!")
            return
        curr = self.front
        while curr:
            print(curr.data,end=" -> ")
            curr = curr.next


pq = PriorityQueue()
pq.enqueue(40, 1)
pq.enqueue(50, 2)
pq.enqueue(60, 3)
pq.enqueue(70, 0)
pq.display()
print()
pq.dequeue()
pq.display()