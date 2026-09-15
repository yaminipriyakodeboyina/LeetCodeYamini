class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:



        '''
        iterate over the nums:
            
            while deque and lastelement < current:
                pop
            append

            if i >= k:
                if i-k = deque[0]
                    popleft

            if i == k-1:
                ans.append(dequep[0])


        '''
        result = []
        n = len(nums)
        queue = deque()
        for i in range(n):

            while queue and nums[queue[-1]] <= nums[i]:
                queue.pop()
            queue.append(i)

            if i >= k:
                if i-k == queue[0] :
                    queue.popleft()
                
            if i >= k-1:
                result.append(nums[queue[0]])
        return result

        # '''

        # iterate through the nums

        #     while deque and deque[-1] < nums[i]:
        #         pop the last elembt from deque
        #     deque.append(nums[i])

        #     if i >k:
        #         if left == dequeu[0]
        #             popleft
        #         left += 1
        #     result.append(dequeu[0])
        # return result

        # Time compleity O(n)
        # Space complexity O(k+n)
        # '''
        # n = len(nums)
        # queue = deque()
        # result = []
        # left = 0
        # for i in range(n):
        #     while queue and nums[queue[-1]] <= nums[i]:
        #         queue.pop()
        #     queue.append(i)

        #     if i > k-1:
        #         if left == queue[0]:
        #             queue.popleft()
        #         left += 1
        #     if i >= k-1:
        #         result.append(nums[queue[0]])
                
        # return result
            
















        
        # # '''
        # # if the window > nums
        # # return max(nums)
        # # window 0 return 0
        # # len(nums) = 0  return 0

        # # len(nums) <k

        # # sliding window
        # # queue
        # # 3,1,4,2,6
        # # [6]

        # # que
        # # min stack
        
        # # itrate oevr the nums
        # #     if queue and queue[0]==i-k:
        # #         queue.popleft()
        # #     if num is greater queu[-1] pop and add the index
        # #     else add index to the queue

        # #     if i >= k
        # #         result.append(queue[0])

        # # return result
        # # '''
        # # if len(nums) < k:
        # #     return [max(nums)]
        # # if len(nums) == 0 or k ==0:
        # #     return []
        # # result = []
        # # queue = deque()
        # # for i in range(len(nums)):
        # #     if queue and i-k == queue[0]:
        # #         queue.popleft()
        # #     while queue and nums[queue[-1]] < nums[i]:
        # #         queue.pop()
        # #     queue.append(i)

        # #     if i >= k-1:
        # #         result.append(nums[queue[0]])
        # # return result

        # # '''
        
        # # '''
            

            

            

        
        