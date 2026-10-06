class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        heap = []

        for i in range(len(stones)): # [1]
            heapq.heappush(heap, -stones[i])


        while len(heap) > 1:
            y = heapq.heappop(heap) #  -8
            x = heapq.heappop(heap) # -7
            diff = abs(-y+x)
            if diff > 0:
                heapq.heappush(heap, -diff)
        
        return -heap[0] if len(heap) > 0 else 0
        