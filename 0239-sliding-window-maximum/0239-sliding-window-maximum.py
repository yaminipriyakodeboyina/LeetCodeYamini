class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        '''
        return max of sliding window
        max 
        if number enters the window, pop the less elements and add it
        if lesser elemt comes add to queue
        window[0] has max
        pop the elemnts from the window as the number leave the window
        put indexes in the queue
        '''
        # [1,3,-1,-3,5,3,6,7].  queue [4]
        queue = deque()
        result = []
        for i in range(len(nums)): # 4
            if i > k-1:  # 4 > 2
                if queue and i-k == queue[0]: # 4-3 == 1
                    queue.popleft() 
            while queue and nums[queue[-1]] < nums[i]: # -3 < 5 
                queue.pop()
            queue.append(i) #  3
            if i >= k-1:# 2 == 2
                result.append(nums[queue[0]]) # 3, 3

        return result




        






# 1, 2, 3. maintain index
# res = [3,3] append resukt
# 3
# maintain index
        # index = []
        # res = []
        # for i in range(k):
        #     while index and index[-1] < nums[i]:
        #         index.pop()
        #     index.append(i)
        # res.append(nums[index[0]])

        # for i in range(k, len(nums)):
        #     if index and index[0] < nums[i]:

        # '''
        # iterate first k
        # and add max to result
        # interating from k+1 till len(num)-1
        # cal max and save 
        # and resturn result
        # '''


        # # if k > len(nums):
        # #     return max(nums)
        # # result = []
        # # result.append(max(nums[:k]))
        # # for i in range(k, len(nums)):
        # #     result.append(max(nums[i-k+1:i+1]))
        # # return result

        # '''
        # for i in range(len(k)):
        #     while window and window[-1] < nums[i]:
        #         window.pop()
        #     window.append(i)
        # result.append(window[0])
        # for i in range(k,len(nums)):
        #     while window and window[-1] < nums[i]:
        #         window.pop()
        #     window.append(nums[i])
        #     result.append(window[0])
        # return result
        # '''
        # # [1,3,-1,-3,5,3,6,7]
        # window = deque()
        # result = []
        # for i in range(k):  # 0
        #     while window and nums[window[-1]] < nums[i]: # [4]
        #         window.pop()
        #     window.append(i) 
        # result.append(nums[window[0]]) # [3,3,3,5]

        # for i in range(k, len(nums)): # 3
        #     if window[0] == i-k: # 
        #         window.popleft()
        #     while window and nums[window[-1]] < nums[i]: # 
        #         window.pop()
        #     window.append(i)
        #     result.append(nums[window[0]])
        # return result



                

            
        