"""
Queue Data Structure
--------------------
A linear data structure that follows the First-In-First-Out (FIFO) principle.
Elements are added at the rear and removed from the front.

Operations and their Time Complexity:
    enqueue: O(1)
    dequeue: O(1)
    front:   O(1)
    is_empty: O(1)
    size:    O(1)
Space Complexity: O(n)
"""

from collections import deque


class Queue:
    """Queue implementation using collections.deque for O(1) enqueue/dequeue."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        """Add an item to the rear of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Dequeue from an empty queue")
        return self._items.popleft()

    def front(self):
        """Return the front item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Front of an empty queue")
        return self._items[0]

    def is_empty(self):
        """Return True if the queue is empty, False otherwise."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self._items)

    def __str__(self):
        return "Queue (front -> rear): " + str(list(self._items))


if __name__ == "__main__":
    queue = Queue()
    queue.enqueue("A")
    queue.enqueue("B")
    queue.enqueue("C")
    print(queue)
    print("Front:", queue.front())
    print("Dequeue:", queue.dequeue())
    print(queue)
    print("Size:", queue.size())
    print("Is empty:", queue.is_empty())
