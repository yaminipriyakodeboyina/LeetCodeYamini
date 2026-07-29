class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None
class LRUCache:

    def __init__(self, capacity: int):
        self.head = Node(-1, -1)
        self.tail = Node(-1,-1)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.cache = {}
        self.capacity = capacity
        

    def get(self, key: int) -> int:

        if key not in self.cache:
            return -1

        node = self.cache[key]
        self.moveFront(node)
        return node.val

    def moveFront(self, node):
        self.remove(node)
        self.addFront(node)
        
    def addFront(self, node):
        node.next = self.head.next
        self.head.next.prev= node
        self.head.next = node
        node.prev = self.head

    def remove(self, node):
        node.prev.next=node.next
        node.next.prev = node.prev


        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val = value
            self.moveFront(self.cache[key])
            return

        node = Node(key, value)

        if len(self.cache) == self.capacity:
            remove_key = self.tail.prev.key
            self.remove(self.tail.prev)
            del self.cache[remove_key]
            
            
        
        self.cache[key] = node
        self.addFront(node)
        

        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)