class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Inserting at the end
    def append(self, data):
        new_node = DNode(data)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
        new_node.prev = curr

    # Inserting at a 1-based position
    def insert(self, data, pos):
        if pos < 1:
            print("Invalid position")
            return
        new_node = DNode(data)
        if pos == 1:
            new_node.next = self.head
            if self.head:
                self.head.prev = new_node
            self.head = new_node
            return
        curr = self.head
        count = 1
        while curr and count < pos - 1:
            curr = curr.next
            count += 1
        if not curr:
            print("Position out of range")
            return
        new_node.next = curr.next
        new_node.prev = curr
        if curr.next:
            curr.next.prev = new_node
        curr.next = new_node

    # Deleting first node with matching value
    def delete(self, value):
        curr = self.head
        while curr and curr.data != value:
            curr = curr.next
        if not curr:
            print("Value not found")
            return
        if curr.prev:
            curr.prev.next = curr.next
        else:
            self.head = curr.next
        if curr.next:
            curr.next.prev = curr.prev
        curr.prev = curr.next = None

    # Reversing both prev and next pointers
    def reverse(self):
        curr = self.head
        new_head = None
        while curr:
            curr.prev, curr.next = curr.next, curr.prev
            new_head = curr
            curr = curr.prev
        self.head = new_head

    # Counting how many times a value appears
    def count_occurrence(self, value):
        count = 0
        curr = self.head
        while curr:
            if curr.data == value:
                count += 1
            curr = curr.next
        return count

    # Displaying forward
    def display(self):
        if not self.head:
            print("List is empty")
            return
        curr = self.head
        
        while curr:
            print(curr.data,end=" -> ")
            curr = curr.next
        


dll = DoublyLinkedList()
dll.append(10)
dll.append(20)
dll.append(30)
dll.append(40)
dll.append(30)
dll.insert(400, 2)
dll.delete(10)
dll.display()
print("\nReverse :")
dll.reverse()
dll.display()
print("\nOccurrences of 30:", dll.count_occurrence(30))