class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:


        
        # heap = []

        # for num in nums:
        #     heapq.heappush(heap, num)
        #     if len(heap) > k:
        #         heapq.heappop(heap)
        # return heap[0]


        heap = []

        for num in nums:
            if len(heap) < k:
                heapq.heappush(heap, num)
            else:
                if heap[0] < num:
                    heapq.heappush(heap, num)
                    heapq.heappop(heap)
        return heap[0]




        '''
        heap[0]  >= num   add to heap
        heap[0] < num. ignore

        min heap
        '''


        # heap = []

        # for num in nums:
        #     if len(heap) < k:
        #         heapq.heappush(heap, num)
        #     elif heap[0] < num:
        #         heapq.heappop(heap)
        #         heapq.heappush(heap, num)
        # return heap[0]


        # '''
        # nlogn
        # find kth value

        # heap 

        # heap = []

        # for i in range(len(nums)):
        #     if len(heap) < k or heap[0] < nums[i]:
        #         heapq.heappush(heap, nums[i])
        #     if len(heap) > k:
        #             heapq.heappop(heap)

        # return heap[0]
        # '''

        # heap = []

        # for i in range(len(nums)):
        #     if len(heap) < k or heap[0] < nums[i]:
        #         heapq.heappush(heap, nums[i])
        #     if len(heap) > k:
        #             heapq.heappop(heap)

        # return heap[0] # nlogk. O(k)



        # # if len(nums) < 1:
        # #     return None
        # # heap = list()
        # # for i in range(len(nums)):
        # #     if len(heap) < k:
        # #         heapq.heappush(heap, nums[i])
        # #     else:
        # #         if heap[0] < nums[i]:
        # #             heapq.heappushpop(heap, nums[i])
        # # return heap[0]

        
        