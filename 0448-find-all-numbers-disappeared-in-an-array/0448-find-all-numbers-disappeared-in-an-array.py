class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        
        for i in range(0, len(nums)):
            k = nums[abs(nums[i]-0)-1]
            if k >= 0:
                nums[abs(nums[i]-0)-1] *= -1
            
        result = []
        for i in range(0, len(nums)):
            if nums[i] > 0:
                result.append(i+1)
        return result

# s= Solution()
# print(s.findDisappearedNumbers([2,3,2]))
        