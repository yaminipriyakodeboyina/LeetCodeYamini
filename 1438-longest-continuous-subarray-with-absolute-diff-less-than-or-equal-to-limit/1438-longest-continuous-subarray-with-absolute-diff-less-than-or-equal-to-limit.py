class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:



        '''

        increament right
        max and min subarray by monotonic deque

        whiile diff > limit
            shrink l
        return longest subarray


        '''
        max_queue = deque()
        min_queue = deque()
        result = float("-inf")
        n = len(nums)
        left = 0
        for i in range(n):
            
            while max_queue and nums[max_queue[-1]] < nums[i]:
                max_queue.pop()
            max_queue.append(i)

            while min_queue and nums[min_queue[-1]] > nums[i]:
                min_queue.pop()
            min_queue.append(i)


            while left <=i and abs(nums[max_queue[0]] - nums[min_queue[0]]) > limit:
                if max_queue[0] == left:
                    max_queue.popleft()
                
                if min_queue[0] == left:
                    min_queue.popleft()
                left+=1

            result = max(result, i-left+1)
        return result
            


                
            




        # '''

        # '''

        # '''
        # integer nums

        # integer limit


        # track min and max of the nums

        # min queue

        # max queue

        # min_queue
        # 123. <- monotonic increasing queue

        # max_queue
        # 321. < - monotomic decresing queue

        # iterate over the i:

        #     while min_queue s[i] < min_queue:
        #         pop min_queue
        #     append s[i] to the min_queue

        #     while max_queue and s[i] > max_queue[-1]:
        #         pop max_queue
        #     append s[i] to the max_queue

        #     diff abs(min_queu[0]-max_queue[0])

        #     while diff > limit:
        #         left == min_queue[0]
        #             popleft

        #         right == max_queue0[]:
        #             popleft
        #     result = max(result, i=left+1)
        # return result

        # O(n) SC O(n)

        # '''

        # # result = 0
        # # left = 0
        # # min_queue = deque()
        # # max_queue = deque()

        # # for i in range(len(nums)):

        # #     while min_queue and nums[i] <= nums[min_queue[-1]]:
        # #         min_queue.pop()
        # #     min_queue.append(i)

        # #     while max_queue and nums[i] >= nums[max_queue[-1]]:
        # #         max_queue.pop()
        # #     max_queue.append(i)

        # #     while left <= i and min_queue and max_queue and abs(nums[max_queue[0]]-nums[min_queue[0]]) > limit:
        # #         if left == max_queue[0]:
        # #             max_queue.popleft()

        # #         if left == min_queue[0]:
        # #             min_queue.popleft()
                
        # #         left+=1
        # #     result = max(result, i-left+1)
        # # return result
        