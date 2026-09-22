class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:

        # prefix = [0]

        # for number in nums:
        #     prefix.append(prefix[-1]+number)

        # candidates = deque()
        # result = len(nums) + 1
        # for i, current in enumerate(prefix):

        #     while candidates and current - prefix[candidates[0]] >= k:
        #         result = min(result, i - candidates.popleft())

        #     while candidates and prefix[candidates[-1]] >= current:
        #         candidates.pop()

        #     candidates.append(i)
        # return result if result != len(nums)+1 else -1



        '''
        atleast k ->.  >= k

        return -1

        prefix sum 
        deque

        result = len(nums)+1
        add 0 to prefix
        cal prefix sum
        deque
        itearte over nums
            while dequeu and current - deque[0] >= k:
                result 
                popleft from deque
            
            while dequeue and dequ[-1] > current:
                dequeu.pop()
            append current index to deque
        return result != len(nums)+1 else -1



        '''


        # prefix = [0]

        # for number in nums:
        #     prefix.append(prefix[-1]+number)


        # candidate = deque()

        # result = len(nums)+1

        # for i in range(len(prefix)):

        #     while candidate and prefix[i] - prefix[candidate[0]] >= k:
        #         result = min(result, i-candidate.popleft())

        #     while candidate and prefix[candidate[-1]] >= prefix[i]:
        #         candidate.pop()

        #     candidate.append(i)
        # return result if result != len(nums)+1 else -
        


        n = len(nums)

        queue = deque()

        prefix = [0]
        result = n+1
        for i in range(n):
            prefix.append(prefix[-1] + nums[i])

        for right in range(n+1):

            while queue and prefix[right] - prefix[queue[0]] >= k:
                left = queue.popleft()
                result = min(result, right-left)

            while queue and prefix[queue[-1]] > prefix[right]:
                queue.pop()
            queue.append(right)

        return -1 if result == n+1 else result
                



            

        
            




        