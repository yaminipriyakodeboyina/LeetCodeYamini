class RandomizedCollection:

    '''
    value -> index1, index2

    array,  (index - > value). value, value

    value 
        1st time -> insert = len(self.list)
        2nd time -> insert =  self.map[value].append(len(self.list))
        
    list
        1st time append
        2nd time append

    delete
        1st one
        get index
        if index != lastindex:
            last_val - > last_index to last_val -> index
        del val
        
        if index != lastindex:
            list[index] = las_val
        list.pop()

        2nd 
        get index
        remove the index from set
        las


    '''

    def __init__(self):
        self.list = list()
        self.map = defaultdict(set)

        

    def insert(self, val: int) -> bool:
        result = True
        if val in self.map:
            result = False
        self.map[val].add(len(self.list))
        self.list.append(val)
        return result

    def remove(self, val: int) -> bool:
        if val not in self.map:
            return False
        index = self.map[val].pop()
        if index == len(self.list)-1:
            if not self.map[val]:
                del self.map[val]
            self.list.pop()
        else:
            last_val = self.list[-1]
            last_index = len(self.list)-1
            self.map[last_val].remove(last_index)
            self.map[last_val].add(index)
            if not self.map[val]:
                del self.map[val]
            self.list.pop()
            self.list[index] = last_val
        return True


    def getRandom(self) -> int:
        index = random.randrange(len(self.list))
        return self.list[index]
        


# Your RandomizedCollection object will be instantiated and called as such:
# obj = RandomizedCollection()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()