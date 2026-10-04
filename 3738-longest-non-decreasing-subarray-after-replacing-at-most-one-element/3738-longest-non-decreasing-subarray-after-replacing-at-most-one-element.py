class Solution:
    def longestSubarray(self, nums: List[int]) -> int:


        '''
        duplicates
        
        1   1   2   5   2
        index
        iterate over the nums
            nums[i-1]>= nums[i]:
                n +=1
            if n > k:
                left = 0
                n-=1
                result = max(result, i-left+1)

        '''
        
        n = len(nums)

        if n == 0:
            return 0

        left = [1]*n

        right = [1]*n

        for i in range(1,n):
            if nums[i-1] <= nums[i]:
                left[i] = left[i-1]+1
        

        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                right[i] = right[i+1]+1

        result = max(left)
        for i in range(n):
            left_length = left[i-1] if i > 0 else 0
            right_length = right[i+1] if i <n-1 else 0
            
            can_connect = (i==0 or i == n-1 or nums[i-1] <= nums[i+1])
           

            if can_connect:
                result = max(result, left_length + 1 + right_length)
            else:
                result = max(result, left_length+1, right_length+1)
        return result


