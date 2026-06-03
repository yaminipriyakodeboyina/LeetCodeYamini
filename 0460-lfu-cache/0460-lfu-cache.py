class LFUCache:

    def __init__(self, capacity: int):
        self.capacity  = capacity
        self.key2val = defaultdict(int)
        self.key2freq = defaultdict(int)
        self.freq2key = defaultdict(OrderedDict)
        self.minimum = float("inf")
        

    def get(self, key: int) -> int:
        if key not in self.key2val:
            return -1

        old_freq = self.key2freq[key]
        self.key2freq[key] += 1
        new_freq = self.key2freq[key]
        self.freq2key[new_freq][key] = 1
        del self.freq2key[old_freq][key]
        if len(self.freq2key[old_freq]) == 0:
            del self.freq2key[old_freq]
            if self.minimum == old_freq:
                self.minimum = new_freq
        return self.key2val[key]

        

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return 

        if key in self.key2val:
            self.get(key)
            self.key2val[key] = value
            return

        if self.capacity == len(self.key2val):
            del_key, _ = self.freq2key[self.minimum].popitem(last=False)
            if len(self.freq2key[self.minimum]) == 0:
                del self.freq2key[self.minimum]
            del self.key2freq[del_key]
            del self.key2val[del_key]

        self.key2val[key] = value
        self.key2freq[key] = 1
        self.freq2key[1][key] = 1
        self.freq2key[1].move_to_end(key, last=True)
        if self.minimum > 1:
            self.minimum = 1
         
    
        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
'''
key -> value
key -> freqiency
frequency -> key
minimum
'''