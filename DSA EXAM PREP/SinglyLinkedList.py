class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # Inserting at the end
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    # Inserting at a 1-based position
    def insert(self, data, pos):
        if pos < 1:
            print("Invalid position")
            return
        new_node = Node(data)
        if pos == 1:
            new_node.next = self.head
            self.head = new_node
            return
        temp = self.head
        count = 1
        while temp and count < pos - 1:
            temp = temp.next
            count += 1
        if not temp:
            print("Position out of range")
            return
        new_node.next = temp.next
        temp.next = new_node

    # Deleting first node with matching value
    def delete(self, value):
        if not self.head:
            print("List is empty")
            return
        if self.head.data == value:
            self.head = self.head.next
            return
        prev = None
        curr = self.head
        while curr and curr.data != value:
            prev = curr
            curr = curr.next
        if not curr:
            print("Value not found")
            return
        prev.next = curr.next

    # Reversing pointers in-place
    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        self.head = prev

    # Finding the middle element
    def middle(self):
        if not self.head:
            print("List is empty")
            return
        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        print("Middle node:", slow.data)

    # Printing sum of every two consecutive nodes
    def consecutive_sum(self):
        if not self.head or not self.head.next:
            print("At least two nodes required")
            return
        curr = self.head
        while curr.next:
            print(f"{curr.data} + {curr.next.data} = {curr.data + curr.next.data}")
            curr = curr.next

    # Displaying the list
    def display(self):
        if not self.head:
            print("List is empty")
            return
        temp = self.head
        while temp:
            print(temp.data,end=" -> ")
            temp = temp.next


sll = SinglyLinkedList()
sll.append(10)
sll.append(20)
sll.append(30)
sll.append(40)
sll.insert(400, 2)
sll.display()
print()
sll.middle()
sll.consecutive_sum()
sll.delete(10)
sll.reverse()
sll.display()