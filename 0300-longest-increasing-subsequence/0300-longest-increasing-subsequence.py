class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        '''
        matrix 


        '''
        sub = [nums[0]]
        for i in range(1,len(nums)):
            if sub[-1] < nums[i]: # 2, 3, 7, 18
                sub.append(nums[i])
            else:
                j = 0 # 0 
                while nums[i] > sub[j]: # 10 >
                    j+= 1
                sub[j] = nums[i]
        return len(sub)

