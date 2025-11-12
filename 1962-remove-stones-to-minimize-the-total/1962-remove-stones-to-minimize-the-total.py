class Solution:
    def minStoneSum(self, piles: List[int], k: int) -> int:

#         negate all the numbers to have maxheap
#         heapify the piles
#         repeat k times
    #          pop element and do floor(piles[i] / 2)
#               push element -floor(piles[i] / 2) to heap

        max_piles = [-pile for pile in piles]
        heapq.heapify(max_piles)
        for i in range(k):
            maxElement = -heapq.heappop(max_piles)
            heapq.heappush(max_piles, -maxElement + math.floor(maxElement/2))
        return -sum(max_piles)



        