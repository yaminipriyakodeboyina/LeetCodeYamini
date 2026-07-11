class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count_dict = Counter(nums)
        heap = []
        result = []
        for num in count_dict:
            if len(heap) < k:
                heapq.heappush(heap, (count_dict[num],num))
            elif heap[0][0] < count_dict[num]:
                heapq.heappop(heap)
                heapq.heappush(heap, (count_dict[num],num))
        
        
        return [num[1] for num in heap]















        # c = Counter(nums) #1-3, 2-2, 3-1
        # heap = []
        # for key in c: # 1
        #     if len(heap) < k or heap[0][0] < c[key] : #
        #         heapq.heappush(heap,(c[key], key)) # (3,1) ()
            
        #     if len(heap)> k:
        #         heapq.heappop(heap)
        # return [item[1] for item in heap]


        