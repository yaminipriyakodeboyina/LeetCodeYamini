class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        '''
        nlogn
        find kth value

        heap 

        heap = []

        for i in range(len(nums)):
            if len(heap) < k or heap[0] < nums[i]:
                heapq.heappush(heap, nums[i])
            if len(heap) > k:
                    heapq.heappop(heap)

        return heap[0]
        '''

        heap = []

        for i in range(len(nums)):
            if len(heap) < k or heap[0] < nums[i]:
                heapq.heappush(heap, nums[i])
            if len(heap) > k:
                    heapq.heappop(heap)

        return heap[0]



        # if len(nums) < 1:
        #     return None
        # heap = list()
        # for i in range(len(nums)):
        #     if len(heap) < k:
        #         heapq.heappush(heap, nums[i])
        #     else:
        #         if heap[0] < nums[i]:
        #             heapq.heappushpop(heap, nums[i])
        # return heap[0]

        
        