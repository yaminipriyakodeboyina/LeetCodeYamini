class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        if len(nums) < 1:
            return 0
        i = 0 
        j = 0
        s = 0
        result = float("inf")

        while j < len(nums):
            s += nums[j]
            if s >= target:
                while s >= target:
                    result = min(result, j-i+1)
                    s -= nums[i]
                    i += 1
            j += 1
        return 0 if result == float("inf") else result
            
# i,j,s,r- 0,0,0,f
# i,j,s,r- 0,1,2,f
# i,j,s,r- 0,2,5,f
# i,j,s,r- 0,3,6,f
# i,j,s,r- 0,3,8,f - 1,4,6,4
# i,j,s,r- 1,4,10,4 - 3,5,6,3
# i,j,s,r- 3,5,10,3 - 4,5,9,3
# i,j,s,r- 4,5,7,2 - 5,5,3,2
# 5,6,3,2



        