from collections import OrderedDict

class LRUCache:

    def __init__(self, capacity: int):
        '''
        capacity = 
        ordereddict

        '''
        self.capacity = capacity
        self.dict = collections.OrderedDict()
    def get(self, key:int) -> int:
        '''
        move_to_end(key,false)
        '''
        if key not in self.dict:
            return -1
        self.dict.move_to_end(key, last=False)
        return self.dict[key]

    def put(self, key:int, value:int) -> None:
        '''

        move_to_end(False)

        capacity > n
        popiten(last==true)
        '''
        if self.capacity <= 0:
            return
        if key not in self.dict:
            if self.capacity == len(self.dict):
                self.dict.popitem(last=True)
        self.dict[key] = value
        self.dict.move_to_end(key, last=False)


        





# class LRUCache:

#     def __init__(self, capacity: int):






#         # self.list = OrderedDict()
#         # self.capacity = capacity
        

#     def get(self, key: int) -> int:
#         # if key in self.list:
#         #     self.list.move_to_end(key)
#         #     return self.list[key]
#         # return -1
        

#     def put(self, key: int, value: int) -> None:
#         # if key not in self.list: 
#         #     if len(self.list)+1 > self.capacity:
#         #         self.list.popitem(last=False)  
#         # self.list[key] = value
#         # self.list.move_to_end(key)
        


# # Your LRUCache object will be instantiated and called as such:
# # obj = LRUCache(capacity)
# # param_1 = obj.get(key)
# # obj.put(key,value)


cache = LRUCache(2)

cache.put(1,3)
print(cache.get(1))
cache.put(2,4)
cache.put(3,5)
print(cache.get(1))
print(cache.get(2))
print(cache.get(3))
