import heapq

class Pair:
    def __init__(self, word, freq):
        self.word = word
        self.freq = freq
    def __lt__(self, p):
        return self.freq < p.freq or (self.freq == p.freq and self.word > p.word) # 2, zat.  2, pinc

class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:

        h = []
        cnts = Counter(words)

        for word, count in cnts.items():
            heapq.heappush(h, Pair(word, count))
            if len(h) > k:
                heapq.heappop(h)
            
        return [p.word for p in sorted(h, reverse=True)]

        


       