class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:


        '''
        longest subarray

        any two elements , min and max

        monotonic deque

        sliding window
        max_queu and min_queue
        iterate over the nums:

            max_queue is monotomic decreasing queue. 
             
            min_queue is monotonic increasung queue

            if window is not valid
                decrent left

            cal window and store max in result

        return result
        '''
        n = len(nums)
        min_queue = deque()
        max_queue = deque()
        result = float("-inf")
        left = 0

        for i in range(n):
            
            while min_queue and nums[min_queue[-1]] > nums[i]:
                min_queue.pop()
            
            min_queue.append(i)

            while max_queue and nums[max_queue[-1]] < nums[i]:
                max_queue.pop()

            max_queue.append(i)

            while left <= i and abs(nums[max_queue[0]] - nums[min_queue[0]]) > limit:

                if left == max_queue[0]:
                    max_queue.popleft()
                
                if left == min_queue[0]:
                    min_queue.popleft()

                left+=1

            result = max(result, i-left+1)
        return result
        