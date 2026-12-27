class CSNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularSinglyLinkedList:
    def __init__(self):
        self.head = None

    def _get_tail(self):
        if not self.head:
            return None
        tail = self.head
        while tail.next != self.head:
            tail = tail.next
        return tail

    # Inserting at the end and looping back to head
    def append(self, data):
        new_node = CSNode(data)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            return
        tail = self._get_tail()
        tail.next = new_node
        new_node.next = self.head

    # Inserting at a 1-based position
    def insert(self, data, pos):
        if pos < 1:
            print("Invalid position")
            return
        new_node = CSNode(data)
        if pos == 1:
            if not self.head:
                self.head = new_node
                new_node.next = self.head
                return
            tail = self._get_tail()
            new_node.next = self.head
            self.head = new_node
            tail.next = self.head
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
        curr.next = new_node

    # Deleting first node with matching value
    def delete(self, value):
        if not self.head:
            print("List is empty")
            return

        if self.head.data == value and self.head.next == self.head:
            self.head = None
            return

        if self.head.data == value:
            tail = self._get_tail()
            self.head = self.head.next
            tail.next = self.head
            return

        prev = self.head
        curr = self.head.next
        while curr != self.head and curr.data != value:
            prev = curr
            curr = curr.next

        if curr == self.head:
            print("Value not found")
            return
        prev.next = curr.next

    # Reversing the circular list
    def reverse(self):
        if not self.head or self.head.next == self.head:
            return
        prev = self._get_tail()
        curr = self.head
        start = self.head
        while True:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
            if curr == start:
                break
        self.head = prev

    # Displaying once around the loop
    def display(self):
        if not self.head:
            print("List is empty")
            return
        curr = self.head
        while True:
            print(curr.data,end=" -> ")
            curr = curr.next
            if curr == self.head:
                break


csll = CircularSinglyLinkedList()
csll.append(10)
csll.append(20)
csll.append(30)
csll.append(40)
csll.display()
csll.delete(100)
csll.delete(10)
csll.insert(400, 2)
print()
csll.display()
csll.reverse()
print()
csll.display()