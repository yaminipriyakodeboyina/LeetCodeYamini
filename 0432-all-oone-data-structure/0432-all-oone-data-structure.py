class Node:
    def __init__(self, freq):
        self.freq = freq
        self.keys = set()
        self.prev = None
        self.next = None

class AllOne:

    def __init__(self):
        self.map = {}
        self.head = Node(-1)
        self.tail = Node(-1)
        self.head.next = self.tail
        self.tail.prev = self.head
        

    def inc(self, key: str) -> None:

        if key in self.map:
            old_node = self.map[key]
            old_freq = old_node.freq
            new_freq = old_freq + 1
            old_node.keys.remove(key)
            if old_node.next == self.tail or old_node.next.freq > new_freq:
                new_node = Node(new_freq)
                new_node.keys.add(key)
                new_node.next = old_node.next
                new_node.prev = old_node
                new_node.next.prev = new_node
                old_node.next = new_node
                self.map[key] = new_node
            else:
                next_node = old_node.next
                next_node.keys.add(key)
                self.map[key] = next_node
            if not old_node.keys:
                old_node.prev.next = old_node.next
                old_node.next.prev = old_node.prev
        else:
            
            if self.head.next == self.tail or self.head.next.freq != 1:
                new_node = Node(1)
                new_node.keys.add(key)
                new_node.next = self.head.next
                new_node.prev = self.head
                new_node.next.prev = new_node
                self.head.next = new_node
                self.map[key] = new_node
            else:
                self.map[key] = self.head.next
                self.head.next.keys.add(key)
        
        

        
                



    def dec(self, key: str) -> None:
        old_node = self.map[key]
        old_freq = old_node.freq
        new_freq  = old_freq - 1
        old_node.keys.remove(key)
        if new_freq != 0:
            
            if old_node.prev == self.head or old_node.prev.freq < new_freq:
                new_node = Node(new_freq)
                new_node.keys.add(key)

                new_node.prev = old_node.prev
                new_node.next = old_node
                new_node.prev.next = new_node
                old_node.prev = new_node
                self.map[key] = new_node
            else:
                prev_node = old_node.prev
                prev_node.keys.add(key)
                self.map[key] = prev_node
        else:
            
            del self.map[key]

        if not old_node.keys:
            old_node.prev.next = old_node.next
            old_node.next.prev = old_node.prev
    
        

    def getMaxKey(self) -> str:
        if self.tail.prev == self.head:
            return ""
        return next(iter(self.tail.prev.keys))
        

    def getMinKey(self) -> str:
        if self.head.next == self.tail:
            return ""
        return next(iter(self.head.next.keys))
        


# Your AllOne object will be instantiated and called as such:
# obj = AllOne()
# obj.inc(key)
# obj.dec(key)
# param_3 = obj.getMaxKey()
# param_4 = obj.getMinKey()