class Array:
    """
    Simple Array implementation with basic operations.
    """

    def __init__(self):
        self.data = []

    def insert(self, value):
        """Insert element at end."""
        self.data.append(value)

    def delete(self, value):
        """Delete first occurrence."""
        if value in self.data:
            self.data.remove(value)

    def access(self, index):
        """Access element by index."""
        return self.data[index]

    def display(self):
        print(self.data)

#stack Implementation
class Stack:
    """
    Stack implementation using Python list.
    LIFO structure.
    """

    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()

    def peek(self):
        return self.stack[-1]

    def is_empty(self):
        return len(self.stack) == 0
    
#Queue Implementation
class Queue:
    """
    Queue implementation using list.
    FIFO structure.
    """

    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.queue.pop(0)

    def is_empty(self):
        return len(self.queue) == 0
    
#Linked list implementation
class Node:
    """Node for linked list"""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly Linked List"""

    def __init__(self):
        self.head = None

    def insert(self, data):

        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    def delete(self, key):

        temp = self.head

        if temp and temp.data == key:
            self.head = temp.next
            return

        prev = None

        while temp and temp.data != key:
            prev = temp
            temp = temp.next

        if temp is None:
            return

        prev.next = temp.next

    def traverse(self):

        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")
