"""
Linked List Data Structure
--------------------------
A linear data structure where each element (node) contains a value and a
reference (pointer) to the next node in the sequence.

Operations and their Time Complexity:
    append (end):       O(n)  - O(1) if tail pointer maintained
    prepend (front):    O(1)
    insert (position):  O(n)
    delete (value):     O(n)
    search:             O(n)
    display:            O(n)
Space Complexity: O(n)
"""


class Node:
    """A single node in the linked list."""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly Linked List implementation."""

    def __init__(self):
        self.head = None

    def append(self, data):
        """Add a node with the given data at the end of the list."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def prepend(self, data):
        """Add a node with the given data at the beginning of the list."""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert(self, data, position):
        """Insert a node at the specified (0-based) position."""
        if position == 0:
            self.prepend(data)
            return
        new_node = Node(data)
        current = self.head
        for _ in range(position - 1):
            if current is None:
                raise IndexError("Position out of range")
            current = current.next
        if current is None:
            raise IndexError("Position out of range")
        new_node.next = current.next
        current.next = new_node

    def delete(self, data):
        """Remove the first node with the given data."""
        if self.head is None:
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next

    def search(self, data):
        """Return True if data exists in the list, False otherwise."""
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    def to_list(self):
        """Return all node values as a Python list."""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __str__(self):
        elements = self.to_list()
        return " -> ".join(str(e) for e in elements) + " -> None"


if __name__ == "__main__":
    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    ll.append(3)
    ll.prepend(0)
    print("List:", ll)

    ll.insert(10, 2)
    print("After insert 10 at position 2:", ll)

    ll.delete(10)
    print("After delete 10:", ll)

    print("Search 2:", ll.search(2))
    print("Search 9:", ll.search(9))
