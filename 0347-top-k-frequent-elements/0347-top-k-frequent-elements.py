class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        c = Counter(nums) #1-3, 2-2, 3-1
        heap = []
        for key in c: # 1
            if len(heap) < k or heap[0][0] < c[key] : #
                heapq.heappush(heap,(c[key], key)) # (3,1) ()
            
            if len(heap)> k:
                heapq.heappop(heap)
        return [item[1] for item in heap]


        