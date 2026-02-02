class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        
        
        count =0
        while len(nums) > 1:
            isAscending = True
            minSum = float("inf")
            targetIndex = -1
            for i in range(len(nums)-1):
                s = nums[i] + nums[i+1]
                if nums[i] > nums[i+1]:
                    isAscending = False
                if minSum > s:
                    minSum = s
                    targetIndex = i
            if isAscending:
                break
            nums[targetIndex]= minSum
            count +=1
            nums.pop(targetIndex+1)
        return count
            
