
class Node:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.cache = {}

    def get(self, key: int) -> int:
        
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self.moveFront(node)
        return node.value


    def put(self, key: int, value: int) -> None:
        
        if self.capacity == 0:
            return

        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.moveFront(node)
            return

        if len(self.cache) == self.capacity:

            last_node = self.tail.prev
            last_key = last_node.key
            self.removeNode(last_node)
            del self.cache[last_key]

        node = Node(key, value)
        self.cache[key] = node
        self.addFront(node)
        return

    def moveFront(self, node):
        if node.prev == self.head:
            return

        self.removeNode(node)
        self.addFront(node)
        return


    def removeNode(self, node):
        
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node


        
    def addFront(self, node):
        node.next = self.head.next
        node.next.prev = node
        node.prev = self.head
        self.head.next = node
        return
        

        
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)

'''
capacity - 2

4-pan
3-fan

key -> node

Node:
    key
    value

add
update 

add
remove
update

1 <-> 3 
'''












'''

class Node:
    def __init__(self, key=-1, value=-1):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]

        if self.head.next == node:
            return node.value

        self.move_front(node)
        return node.value

    def add(self, key, value):
        if self.capacity == 0:
            return

        if key in self.cache:
            node = self.cache[key]
            node.value = value
            if self.head.next == node:
                return
            self.move_front(node)
            return

        if len(self.cache) == self.capacity:
            last_node = self.tail.prev
            self.remove(last_node)

        new_node = Node(key, value)
        
        self.add_front(new_node)
        self.cache[key] = new_node
        return

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.cache:
            node = self.cache[key]
            node.value = value
            if self.head.next == node:
                return
            self.move_front(node)
            return

        if len(self.cache) == self.capacity:
            last_node = self.tail.prev
            self.remove(last_node)
            del self.cache[last_node.key]

        new_node = Node(key, value)
        self.add_front(new_node)
        self.cache[key] = new_node
        return

    def remove(self,node):
        node.prev.next= node.next
        node.next.prev = node.prev


    def add_front(self,node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next = node
        node.next.prev = node



    def move_front(self,node):
        self.remove(node)
        self.add_front(node)

'''