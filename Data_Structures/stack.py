"""
Stack Data Structure
--------------------
A linear data structure that follows the Last-In-First-Out (LIFO) principle.
Elements are added and removed from the same end, called the "top".

Operations and their Time Complexity:
    push:    O(1)
    pop:     O(1)
    peek:    O(1)
    is_empty: O(1)
    size:    O(1)
Space Complexity: O(n)
"""


class Stack:
    """Stack implementation using a Python list."""

    def __init__(self):
        self._items = []

    def push(self, item):
        """Add an item to the top of the stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Pop from an empty stack")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Peek at an empty stack")
        return self._items[-1]

    def is_empty(self):
        """Return True if the stack is empty, False otherwise."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)

    def __str__(self):
        return "Stack (top -> bottom): " + str(self._items[::-1])


if __name__ == "__main__":
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.push(30)
    print(stack)
    print("Peek:", stack.peek())
    print("Pop:", stack.pop())
    print(stack)
    print("Size:", stack.size())
    print("Is empty:", stack.is_empty())
