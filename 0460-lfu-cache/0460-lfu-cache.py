import collections
class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.key_to_val = {}
        self.key_to_freq  = defaultdict(int)
        self.freq_to_key = collections.defaultdict(collections.OrderedDict)
        self.min_freq = None


    def get(self, key: int) -> int:
        if key not in self.key_to_val:
            return -1

        old_freq = self.key_to_freq[key]
        new_freq = old_freq+1
        self.key_to_freq[key] = new_freq
        self.freq_to_key[new_freq][key] = 1
        self.freq_to_key[old_freq].pop(key)
        if not self.freq_to_key[old_freq]:
            del self.freq_to_key[old_freq]
            if self.min_freq == old_freq:
                self.min_freq = new_freq
        return self.key_to_val[key]
        

    def put(self, key: int, value: int) -> None:

        if key in self.key_to_val:
            self.key_to_val[key] = value
            self.get(key)
            return

        if self.capacity == len(self.key_to_val):
            remove_key,_ = self.freq_to_key[self.min_freq].popitem(last=False)
            del self.key_to_freq[remove_key]
            del self.key_to_val[remove_key]

        self.min_freq =1
        self.key_to_val[key] = value
        self.key_to_freq[key] = 1
        self.freq_to_key[1][key]=1
        return
        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)

'''
frequency for each key

key - val
key - frequemcy
frequency - keys. - Ordereddict
min_frequency


getkey
    if key not in cache
        return -1
    
    keu - frq+1
    delete the key from old -> key by del key
    if len(orderedDict) == 0:
        if frq == min
            min_fre = new_freq
        del frequency
    add the key to ndewfq -> keys add to front


put:
    if key in self,cache
        put the new value
        get
    if capcity == len:
        delete the min frequency val
        delete the key - val
        delete key-freq


    add the new key- val
    key -1
    for 1 add the key to oredredidtc
    if min_fre > 1:
        min_freq =1



'''



