class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)


    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        return self.binary_search(key, timestamp)


    def binary_search(self, key, timestamp):

        values = self.store[key]
        #values.sort()
        if not values or values[0][0] > timestamp:
            return ""
        
        left = 0
        right = len(values)

        while left < right:

            mid = (left+right)//2

            if values[mid][0] > timestamp:
                right = mid
            else:
                left = mid + 1
        return values[left-1][1]
        


        
'''
numtiple values for same key

timestamp_pre <= timestamp

'''

# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)


'''
  def __init__(self):
        self.key_timestamp = defaultdict(list)
        self.key_timestamp_value = OrderedDict()
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        
        if key in self.key_timestamp:
            bisect.insort(self.key_timestamp, timestamp)
            self.key_timestamp_value[key][timestamp]= value
        

    def get(self, key: str, timestamp: int) -> str:
        index = bisect.bisect_left(self.key_timestamp, timestamp)
        return self.key_timestamp_value[key][self.key_timestamp[index]]
        

'''