class BSTNode:
    def __init__(self, value):
        self.left = None
        self.data = value
        self.right = None


class _QueueNode:
    def __init__(self, tree_node):
        self.tree_node = tree_node
        self.next = None


class _LinkedQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, tree_node):
        q_node = _QueueNode(tree_node)
        if self.rear is None:
            self.front = self.rear = q_node
        else:
            self.rear.next = q_node
            self.rear = q_node
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            return None
        tree_node = self.front.tree_node
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.size -= 1
        return tree_node


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # Inserting a value following BST ordering
    def insert(self, value):
        new_node = BSTNode(value)
        if self.root is None:
            self.root = new_node
            return

        temp = self.root
        while True:
            if value < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return
                temp = temp.right

    # Left -> Root -> Right
    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node.data, end=" ")
            self.inorder(node.right)

    # Root -> Left -> Right
    def preorder(self, node):
        if node:
            print(node.data, end=" ")
            self.preorder(node.left)
            self.preorder(node.right)

    # Left -> Right -> Root
    def postorder(self, node):
        if node:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.data, end=" ")

    # Searching for a value
    def search(self, value):
        temp = self.root
        while temp is not None:
            if value == temp.data:
                return True
            elif value < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        return False

    # Smallest value in subtree
    def minimum(self, node):
        if node is None:
            print("Tree is Empty")
            return None
        while node.left is not None:
            node = node.left
        return node.data

    # Largest value in subtree
    def maximum(self, node):
        if node is None:
            print("Tree is Empty")
            return None
        while node.right is not None:
            node = node.right
        return node.data

    # Deleting a node (0, 1, or 2 children)
    def delete(self, node, value):
        if node is None:
            return None

        if value < node.data:
            node.left = self.delete(node.left, value)
        elif value > node.data:
            node.right = self.delete(node.right, value)
        else:
            if node.left is None and node.right is None:
                return None
            elif node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                succ = node.right
                while succ.left is not None:
                    succ = succ.left
                node.data = succ.data
                node.right = self.delete(node.right, succ.data)

        return node

    # Total number of nodes
    def count(self, node):
        if node is None:
            return 0
        return 1 + self.count(node.left) + self.count(node.right)

    # Breadth-first level-by-level traversal using a linked queue
    def level_order(self):
        if self.root is None:
            print("Tree is Empty")
            return

        q = _LinkedQueue()
        q.enqueue(self.root)
        level = 0
        while not q.is_empty():
            level_size = q.size
            print(f"Level {level}:", end=" ")
            for _ in range(level_size):
                curr = q.dequeue()
                print(curr.data, end=" ")
                if curr.left is not None:
                    q.enqueue(curr.left)
                if curr.right is not None:
                    q.enqueue(curr.right)
            print()
            level += 1


bst = BinarySearchTree()
for val in [10, 5, 15, 3, 7, 12, 18]:
    bst.insert(val)

print("Inorder:")
bst.inorder(bst.root)
print("\nSearch 7:", bst.search(7))
print("Min:", bst.minimum(bst.root))
print("Max:", bst.maximum(bst.root))
print("Count:", bst.count(bst.root))
print("Level Order:")
bst.level_order()

bst.root = bst.delete(bst.root, 10)
print("Inorder after deleting 10:")
bst.inorder(bst.root)
print()