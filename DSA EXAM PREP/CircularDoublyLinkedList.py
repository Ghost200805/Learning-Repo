class CDNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class CircularDoublyLinkedList:
    def __init__(self):
        self.head = None

    # Inserting at the end
    def append(self, data):
        new_node = CDNode(data)
        if not self.head:
            new_node.next = new_node.prev = new_node
            self.head = new_node
            return
        tail = self.head.prev
        tail.next = new_node
        new_node.prev = tail
        new_node.next = self.head
        self.head.prev = new_node

    # Inserting at a 1-based position
    def insert(self, data, pos):
        if pos < 1:
            print("Invalid position")
            return
        new_node = CDNode(data)
        if pos == 1:
            if not self.head:
                new_node.next = new_node.prev = new_node
                self.head = new_node
                return
            tail = self.head.prev
            new_node.next = self.head
            new_node.prev = tail
            tail.next = new_node
            self.head.prev = new_node
            self.head = new_node
            return

        curr = self.head
        count = 1
        while count < pos - 1 and curr.next != self.head:
            curr = curr.next
            count += 1
        if count != pos - 1:
            print("Position out of range")
            return
        new_node.next = curr.next
        new_node.prev = curr
        curr.next.prev = new_node
        curr.next = new_node

    # Deleting first node with matching value
    def delete(self, value):
        if not self.head:
            print("List is empty")
            return
        curr = self.head
        while True:
            if curr.data == value:
                if curr.next == curr:
                    self.head = None
                else:
                    curr.prev.next = curr.next
                    curr.next.prev = curr.prev
                    if curr == self.head:
                        self.head = curr.next
                return
            curr = curr.next
            if curr == self.head:
                break
        print("Value not found")

    # Displaying once around the loop
    def display(self):
        if not self.head:
            print("List is empty")
            return
        parts = []
        curr = self.head
        while True:
            parts.append(str(curr.data))
            curr = curr.next
            if curr == self.head:
                break
        print(" <-> ".join(parts) + " <-> (head)")


cdll = CircularDoublyLinkedList()
cdll.append(10)
cdll.append(20)
cdll.append(30)
cdll.insert(400, 2)
cdll.display()
cdll.delete(20)
cdll.display()