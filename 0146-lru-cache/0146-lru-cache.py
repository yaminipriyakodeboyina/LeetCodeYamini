from collections import OrderedDict
class LRUCache:

    def __init__(self, capacity: int):
        self.list = OrderedDict()
        self.capacity = capacity
        

    def get(self, key: int) -> int:
        if key in self.list:
            self.list.move_to_end(key)
            return self.list[key]
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key not in self.list: 
            if len(self.list)+1 > self.capacity:
                self.list.popitem(last=False)  
        self.list[key] = value
        self.list.move_to_end(key)
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)