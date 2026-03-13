"""
Hash Map (Hash Table) Data Structure
--------------------------------------
A data structure that maps keys to values using a hash function to compute
an index into an array of buckets. Collisions are resolved by chaining
(each bucket holds a list of key-value pairs).

Operations and their Time Complexity (average / worst):
    set (insert/update): O(1) / O(n)
    get:                 O(1) / O(n)
    delete:              O(1) / O(n)
    contains:            O(1) / O(n)
Space Complexity: O(n)
"""


class HashMap:
    """Hash Map implementation with separate chaining for collision resolution."""

    def __init__(self, capacity=16):
        self._capacity = capacity
        self._size = 0
        self._buckets = [[] for _ in range(self._capacity)]

    def _hash(self, key):
        """Compute the bucket index for a given key."""
        return hash(key) % self._capacity

    def set(self, key, value):
        """Insert or update the key-value pair."""
        index = self._hash(key)
        bucket = self._buckets[index]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1

    def get(self, key):
        """Return the value for the given key. Raises KeyError if not found."""
        index = self._hash(key)
        for k, v in self._buckets[index]:
            if k == key:
                return v
        raise KeyError(key)

    def delete(self, key):
        """Remove the key-value pair. Raises KeyError if not found."""
        index = self._hash(key)
        bucket = self._buckets[index]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -= 1
                return
        raise KeyError(key)

    def contains(self, key):
        """Return True if the key exists in the map, False otherwise."""
        index = self._hash(key)
        for k, _ in self._buckets[index]:
            if k == key:
                return True
        return False

    def size(self):
        """Return the number of key-value pairs stored."""
        return self._size

    def keys(self):
        """Return a list of all keys."""
        result = []
        for bucket in self._buckets:
            for k, _ in bucket:
                result.append(k)
        return result

    def values(self):
        """Return a list of all values."""
        result = []
        for bucket in self._buckets:
            for _, v in bucket:
                result.append(v)
        return result

    def __str__(self):
        pairs = []
        for bucket in self._buckets:
            for k, v in bucket:
                pairs.append(f"{k!r}: {v!r}")
        return "{" + ", ".join(pairs) + "}"


if __name__ == "__main__":
    hm = HashMap()
    hm.set("name", "Alice")
    hm.set("age", 30)
    hm.set("city", "Vilnius")
    print("HashMap:", hm)
    print("Get 'name':", hm.get("name"))
    print("Contains 'age':", hm.contains("age"))
    hm.delete("age")
    print("After deleting 'age':", hm)
    print("Size:", hm.size())
