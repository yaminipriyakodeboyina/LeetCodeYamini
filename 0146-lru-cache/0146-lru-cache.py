class Node:
    def __init__(self,key = 0, val = 0, prev = None, next = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.store = {}

        

    def get(self, key: int) -> int:
        
        if key not in self.store:
            return -1

        node = self.store[key]
        value = node.val
        self.deleteNode(node)
        self.addFront(node)
        return value
        
        

    def put(self, key: int, value: int) -> None:
        '''
        if key in store:
            get node
            delete node
            update the node
            add to front

        else:
            create a node
            delete last node
            add to fromt
            
        '''
        node = None
        if key in self.store:
            node = self.store[key]
            self.deleteNode(node)
            node.val = value
        else:
            node = Node(key,value)
            if self.capacity == len(self.store):
                lastNode = self.tail.prev
                del self.store[lastNode.key]
                self.deleteNode(lastNode)
        self.addFront(node)
        self.store[key] = node

    def addFront(self, node):
        sec_node = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = sec_node
        sec_node.prev = node
    
    def deleteNode(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev



        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)

'''
 head 3,4,2 tail

 doubly linked list. - O(1)

 
'''