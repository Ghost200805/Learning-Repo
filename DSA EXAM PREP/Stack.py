class StackNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    # Pushing onto the top
    def push(self, data):
        new_node = StackNode(data)
        new_node.next = self.top
        self.top = new_node

    # Popping from the top
    def pop(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        val = self.top.data
        self.top = self.top.next
        return val

    # Viewing the top item
    def peek(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        return self.top.data

    # Displaying from top to bottom
    def display(self):
        if self.is_empty():
            print("Stack is empty")
            return
        curr = self.top
        while curr:
            print(curr.data,end=" -> ")
            curr = curr.next


st = Stack()
st.push(10)
st.push(20)
st.push(30)
st.push(40)
st.display()
print("Top:", st.peek())
print("Popped:", st.pop())
st.display()