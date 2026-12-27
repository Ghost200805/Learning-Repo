class DequeNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class Deque:
    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    # Inserting at the front
    def insert_front(self, data):
        new_node = DequeNode(data)
        if not self.front:
            self.front = self.rear = new_node
            return
        new_node.next = self.front
        self.front.prev = new_node
        self.front = new_node

    # Inserting at the rear
    def insert_rear(self, data):
        new_node = DequeNode(data)
        if not self.rear:
            self.front = self.rear = new_node
            return
        new_node.prev = self.rear
        self.rear.next = new_node
        self.rear = new_node

    # Deleting from the front
    def delete_front(self):
        if self.is_empty():
            print("Deque is empty")
            return None
        val = self.front.data
        self.front = self.front.next
        if self.front:
            self.front.prev = None
        else:
            self.rear = None
        return val

    # Deleting from the rear
    def delete_rear(self):
        if self.is_empty():
            print("Deque is empty")
            return None
        val = self.rear.data
        self.rear = self.rear.prev
        if self.rear:
            self.rear.next = None
        else:
            self.front = None
        return val

    # Displaying from front to rear
    def display(self):
        if self.is_empty():
            print("Deque is empty")
            return
        curr = self.front
        parts = []
        while curr:
            parts.append(str(curr.data))
            curr = curr.next
        print(" <-> ".join(parts))


dq = Deque()
dq.insert_rear(20)
dq.insert_front(10)
dq.insert_rear(30)
dq.display()
dq.delete_front()
dq.delete_rear()
dq.display()