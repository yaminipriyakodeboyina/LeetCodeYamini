class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:


        '''
        2/4 =0.5
        51/4 = 12.5
        21/4 = 5

        total = sum(nums[:4])
        maxAvg = total/k

        for i in range(k,len(nums)):
            total  = total - nums[i-4] + nums[i]
            maxAvg = max(maxAvg, total/k)
        return maxAvg
        '''
        if len(nums) == 0 or k ==0:
            return 0
        elif len(nums) == 1:
            return nums[0]
        total = sum(nums[i] for i in range(k)) # 2 sum(nums[i] for i in range(k))
        maxAvg = total/k # 12.5

        for i in range(k,len(nums)): # 5
            total  = total - nums[i-k] + nums[i] # 42
            maxAvg = max(maxAvg, total/k) # 12.5
        return maxAvg # 12.5

        #TC O(n)  SC O(1)















        
        # right = k
        # curr=0
        # for i in range(k):
        #     curr = curr+nums[i]
        # val = curr
        
        # while(right < len(nums)):
        #     curr = curr - nums[right-k] + nums[right]
        #     val = max(val,curr)
        #     right =right+1
        # return val/k
    