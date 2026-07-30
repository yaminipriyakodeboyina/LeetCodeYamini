'''
e,c,b
doubly linked list

get
    key not in cache
    return -1

    get the node and remove the node
    place in front

impletemt remove node and addFront

add:
    if key in cache
        move Front the node
    replace the node val

    if capacity == len(cache):
        remove_key = tail.prev.key
        remove tail.prev
        del cache[remove_key.p]

    create new Node with key and val
    add cache[key] = new node
    place node at fromt

remove
    node.prev.next = node.next
    node.next.prev = node.prev

add front
    node.next = head.next
    head.next = node
    node.next.prev = node
    node.prev = head

moveFront:
    remove node
    add front
'''

class Node:
    def __init__(self, key, val):
        self.key = key
        self.val= val
        self.prev = None
        self. next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.head = Node(-1,-1)
        self.tail = Node(-1,-1)
        self.head.next= self.tail
        self.tail.prev = self.head


    def get(self, key: int) -> int:

        if key not in self.cache:
            return -1

        node = self.cache[key]
        self.move_front(node)
        return node.val

        

        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.move_front(node)
            return

        if len(self.cache) == self.capacity:
            remove_key = self.tail.prev.key
            self.remove_node(self.tail.prev)
            del self.cache[remove_key]
        
        new_node = Node(key, value)
        self.cache[key] = new_node
        self.add_front(new_node)


    def remove_node(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def add_front(self, node):
        node.next = self.head.next
        self.head.next=node
        node.next.prev = node
        node.prev = self.head
        
    def move_front(self, node):
        self.remove_node(node)
        self.add_front(node)

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)