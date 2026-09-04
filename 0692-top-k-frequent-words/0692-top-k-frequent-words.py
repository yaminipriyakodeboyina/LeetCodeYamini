class Word:
            def __init__(self, word, freq):
                self.word = word
                self.freq = freq

            def __lt__(self, other):
                if self.freq != other.freq:
                    return self.freq < other.freq
                return self.word > other.word
class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:

        

        count = Counter(words)
        
        heap = []

        for key in count:
            
            heapq.heappush(heap, Word(key, count[key]))
            if len(heap) > k:
                heapq.heappop(heap)
        result = []
        while heap:
            result.append(heapq.heappop(heap).word)
        return result[::-1]



                # 2.c 2a
                # 2a 2c

