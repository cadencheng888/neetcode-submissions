class LRUCache:

    # create LRUCache with capacity of 2, head <-> tail. put(2, 10), put(1, 4), get(2), put(5, 5) => cache = {2: 10, 5:5}
    # head <-> tail, 

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key in self.cache:
            currNode = self.cache[key]
            self.remove(currNode)
            self.insert(currNode)
            return currNode.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            currNode = self.cache[key]
            self.remove(currNode)
        newNode = Node(key, value)
        self.cache[key] = newNode
        self.insert(newNode)
        if len(self.cache) > self.capacity:
            nodeToRemove = self.head.next
            self.remove(nodeToRemove)
            del self.cache[nodeToRemove.key]

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def insert(self, node):
        node.next = self.tail
        node.prev = self.tail.prev
        self.tail.prev.next = node
        self.tail.prev = node

class Node:
    def __init__(self, key, val):
        self.next = None
        self.prev = None
        self.key = key
        self.val = val
        