from collections import deque
class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:


        '''
        interger nums
        int limit

        longest non empty subarray

        abs(any two) <= limit
        abs(max-min) <= limit

        brute force O(n^2)

        sliding window

        min - deque 
        max - deque

        iterate over over the elemnts < O(n)

            while min_deque and the last element > current
                pop
            append teh current

            deque[0] < min.  < O(n)

            while maxdeque and the last element > current
                pop
            append teh current. 
            deque[0] < max

            while max-min > limit:
                shrink left
                remove left from deque if needed
            store the max length

        TC  O(n)
        SC O(n)
        '''
        n = len(nums)
        
        if n == 0:
            return 0

        max_queue = deque()
        min_queue = deque()
        result = 0
        left = 0
        for i in range(n):
            
            while max_queue and nums[max_queue[-1]] <= nums[i]:
                max_queue.pop()
            
            max_queue.append(i)

            while min_queue and nums[min_queue[-1]] >= nums[i]:
                min_queue.pop()

            min_queue.append(i)

            while max_queue and min_queue and abs(nums[max_queue[0]]-nums[min_queue[0]]) > limit:
                
                if max_queue[0] == left:
                    max_queue.popleft()

                if min_queue[0] == left:
                    min_queue.popleft()

                left += 1

            result = max(result, i-left+1)
        return result
            
            

























        # '''
        # longest subarray

        # any two elements , min and max

        # monotonic deque

        # sliding window
        # max_queu and min_queue
        # iterate over the nums:

        #     max_queue is monotomic decreasing queue. 
             
        #     min_queue is monotonic increasung queue

        #     if window is not valid
        #         decrent left

        #     cal window and store max in result

        # return result
        # '''
        # n = len(nums)
        # min_queue = deque()
        # max_queue = deque()
        # result = float("-inf")
        # left = 0

        # for i in range(n):
            
        #     while min_queue and nums[min_queue[-1]] > nums[i]:
        #         min_queue.pop()
            
        #     min_queue.append(i)

        #     while max_queue and nums[max_queue[-1]] < nums[i]:
        #         max_queue.pop()

        #     max_queue.append(i)

        #     while left <= i and abs(nums[max_queue[0]] - nums[min_queue[0]]) > limit:

        #         if left == max_queue[0]:
        #             max_queue.popleft()
                
        #         if left == min_queue[0]:
        #             min_queue.popleft()

        #         left+=1

        #     result = max(result, i-left+1)
        # return result
        