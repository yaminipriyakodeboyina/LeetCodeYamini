class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:


        count = Counter(nums)
        heap = []
        
        for key in count:
            heapq.heappush(heap, (count[key], key))
            if len(heap) > k:
                heapq.heappop(heap)
        result  = [key for _, key in heap]
        return result





        
        # '''
        # ietarte over teh nums
        # add to heap
        # if heap length > k:
        #     pop heap
        # return heap
        # time complexity O(n+nlogk+k) = O(nlogk)
        # space complexity O(k)
        # '''


        # # heap = []
        # # counter = Counter(nums). # O(n)
        
        # # for key in counter:
        # #     node = (counter[key], key)
        # #     if len(heap) < k: #O(k)
        # #         heapq.heappush(heap, node)
        # #     elif heap[0][0] < node[0]:
        # #         heapq.heappush(heap, node)
        # #         heapq.heappop(heap)
        
        # # return [heap[i][1] for i in range(k)]




        # # count_dict = Counter(nums)
        # # heap = []
        # # result = []
        # # for num in count_dict:
        # #     if len(heap) < k:
        # #         heapq.heappush(heap, (count_dict[num],num))
        # #     elif heap[0][0] < count_dict[num]:
        # #         heapq.heappop(heap)
        # #         heapq.heappush(heap, (count_dict[num],num))
        
        
        # # return [num[1] for num in heap]















        # # # c = Counter(nums) #1-3, 2-2, 3-1
        # # # heap = []
        # # # for key in c: # 1
        # # #     if len(heap) < k or heap[0][0] < c[key] : #
        # # #         heapq.heappush(heap,(c[key], key)) # (3,1) ()
            
        # # #     if len(heap)> k:
        # # #         heapq.heappop(heap)
        # # # return [item[1] for item in heap]


        