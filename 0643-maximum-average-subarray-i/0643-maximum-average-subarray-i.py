class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:


        '''
        fixed window lwngth = k

        < k:
        return 0

        iterate over the num:
            if i >= k:
                sum = nums[k-1]
                add new value
            if i >=k-1
                sum/k
        capture max
        return nax
            

        '''

        n = len(nums)
        if n < k:
            return 0
        result = float("-inf")

        window_sum = 0
        
        for i in range(n):
            if i >= k:
                window_sum -= nums[i-k]
            
            window_sum += nums[i]

            if i >= k-1:
                result = max(result, window_sum/k)

        return result







        # # '''
        # # 2/4 =0.5
        # # 51/4 = 12.5
        # # 21/4 = 5

        # # total = sum(nums[:4])
        # # maxAvg = total/k

        # # for i in range(k,len(nums)):
        # #     total  = total - nums[i-4] + nums[i]
        # #     maxAvg = max(maxAvg, total/k)
        # # return maxAvg
        # # '''
        # # if len(nums) == 0 or k ==0:
        # #     return 0
        # # elif len(nums) == 1:
        # #     return nums[0]
        # # total = sum(nums[i] for i in range(k)) # 2 sum(nums[i] for i in range(k))
        # # maxAvg = total/k # 12.5

        # # for i in range(k,len(nums)): # 5
        # #     total  = total - nums[i-k] + nums[i] # 42
        # #     maxAvg = max(maxAvg, total/k) # 12.5
        # # return maxAvg # 12.5

        # # # sum(nums[i] for i in range(k))

        # # #TC O(n)  SC O(1)

        # if len(nums) == 0 or k==0:
        #     return 0
        # if len(nums) <= k:  
        #     return sum(nums)/k

        # curr_sum = 0
        # result = float("-inf")
        # for i in range(len(nums)):
        #     if i-k >= 0:
        #         curr_sum -= nums[i-k]
        #     curr_sum += nums[i]
        #     if i >= k-1:
        #         result = max(result, curr_sum/k)
        # return result









        
        # # right = k
        # # curr=0
        # # for i in range(k):
        # #     curr = curr+nums[i]
        # # val = curr
        
        # # while(right < len(nums)):
        # #     curr = curr - nums[right-k] + nums[right]
        # #     val = max(val,curr)
        # #     right =right+1
        # # return val/k
    