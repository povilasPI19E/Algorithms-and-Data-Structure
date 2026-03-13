"""
Binary Search Tree (BST) Data Structure
----------------------------------------
A tree data structure where each node has at most two children (left and right).
For every node: all values in the left subtree are less than the node's value,
and all values in the right subtree are greater.

Operations and their Time Complexity (average / worst):
    insert:   O(log n) / O(n)
    search:   O(log n) / O(n)
    delete:   O(log n) / O(n)
    inorder:  O(n)
Space Complexity: O(n)
"""


class BSTNode:
    """A single node in the Binary Search Tree."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Binary Search Tree implementation."""

    def __init__(self):
        self.root = None

    # ------------------------------------------------------------------
    # Insert
    # ------------------------------------------------------------------
    def insert(self, key):
        """Insert a key into the BST."""
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node

    # ------------------------------------------------------------------
    # Search
    # ------------------------------------------------------------------
    def search(self, key):
        """Return True if the key exists in the BST, False otherwise."""
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

    # ------------------------------------------------------------------
    # Delete
    # ------------------------------------------------------------------
    def delete(self, key):
        """Remove a key from the BST."""
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            # Node with only one child or no child
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            # Node with two children: get in-order successor (smallest in right subtree)
            successor = self._min_node(node.right)
            node.key = successor.key
            node.right = self._delete(node.right, successor.key)
        return node

    def _min_node(self, node):
        """Return the node with the minimum key in a subtree."""
        current = node
        while current.left:
            current = current.left
        return current

    # ------------------------------------------------------------------
    # Traversals
    # ------------------------------------------------------------------
    def inorder(self):
        """Return a list of keys in ascending order (in-order traversal)."""
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.key)
            self._inorder(node.right, result)

    def preorder(self):
        """Return a list of keys in pre-order traversal."""
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node:
            result.append(node.key)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self):
        """Return a list of keys in post-order traversal."""
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.key)


if __name__ == "__main__":
    bst = BinarySearchTree()
    for key in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(key)

    print("In-order:  ", bst.inorder())
    print("Pre-order: ", bst.preorder())
    print("Post-order:", bst.postorder())

    print("Search 40:", bst.search(40))
    print("Search 99:", bst.search(99))

    bst.delete(30)
    print("After deleting 30 - In-order:", bst.inorder())
