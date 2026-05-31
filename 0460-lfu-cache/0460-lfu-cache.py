class LFUCache:



    def __init__(self, capacity: int):
        '''
        capacity = 
        key -> val
        keys -> freq
        freq => list[keys]

        '''

        self.capacity = capacity
        self.key_to_value = {}
        self.key_to_freq = defaultdict(int)
        self.freq_to_key = defaultdict(list)
        self.minimum = 0 

    def get(self, key: int) -> int:
        '''
        key -> val else -1
        keys -> freq + 1 = new_freq
        freq -> [].remove(key) if it is empty del key min-> new_freq
        new_freq ->  key
        '''
        if key not in self.key_to_value:
            return -1

        old_freq = self.key_to_freq[key]
        self.key_to_freq[key] = new_freq = old_freq + 1
        self.freq_to_key[old_freq].remove(key)
        if len(self.freq_to_key[old_freq]) == 0:
            del self.freq_to_key[old_freq]
            if self.minimum == old_freq:
                self.minimum = new_freq
        self.freq_to_key[new_freq].append(key)
        return self.key_to_value[key]    

    def put(self, key: int, value: int) -> None:
        '''
        get(key) +
        put[key] -> value
        

        del min and | del f

        if -1:
            key -> freq 1
            freq -> key .append(key)
            min -> freq
            increase capacity

        '''
        if self.capacity == 0:
            return
        if key in self.key_to_value:
            self.get(key)
            self.key_to_value[key] = value
            return
        
        
        n = len(self.key_to_freq)
        if self.capacity == n:
            removed_key = self.freq_to_key[self.minimum][0]
            self.freq_to_key[self.minimum].remove(removed_key)
            del self.key_to_freq[removed_key]
            del self.key_to_value[removed_key]
        self.key_to_freq[key] = 1
        self.freq_to_key[1].append(key)
        self.minimum = 1
        self.key_to_value[key] = value
        


        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)