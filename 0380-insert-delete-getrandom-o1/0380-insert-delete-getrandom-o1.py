class RandomizedSet:

    def __init__(self):
        self.list = list()
        self.map ={}

        

    def insert(self, val: int) -> bool:
        if val in self.map:
            return False
        
        self.map[val] = len(self.list)
        self.list.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.map:
            return False
        index = self.map[val]
        if index == len(self.list)-1:
            del self.map[val]
            self.list.pop()
        else:
            last_val = self.list[-1]
            self.map[last_val] = index
            del self.map[val]
            self.list.pop()
            self.list[index] = last_val

        return True


    def getRandom(self) -> int:
        index = random.randrange(len(self.list))
        return self.list[index]


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()


'''
'''