class Solution:
    def maxSumMinProduct(self, nums: List[int]) -> int:
        '''
        
        3,2,4,5,6

        min* sum of subarray

        max min prod

        min (subarray sum)


        



        '''
        MOD = 10**9 + 7
        n = len(nums)
        prefix_sum = [0]*n
        best = 0
        prefix_sum[0] = nums[0]
        for i in range(1,n):
            prefix_sum[i] += prefix_sum[i-1]+nums[i]

        stack = []
        for i in range(n+1):
            current = nums[i] if i < n else float("-inf")
            
            while stack and nums[stack[-1]] >= current:
                
                mid = stack.pop()
                left = stack[-1] if stack else -1
                right = i
                subarray_sum = prefix_sum[right-1]
                if left >= 0:
                    subarray_sum -= prefix_sum[left] # left+1, right-1
                min_product = nums[mid] * subarray_sum
                best = max(best, min_product)

            # if i < n:
            stack.append(i)
        return best % MOD




        


        