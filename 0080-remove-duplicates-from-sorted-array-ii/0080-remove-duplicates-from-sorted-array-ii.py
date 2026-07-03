class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i = 0
        count = 1
        for j in range(len(nums)):
            if nums[i] != nums[j]:
                i+=1
                nums[i] = nums[j]
                count = 1
            elif j != 0:
                count+=1
                if count <= 2:
                    i+=1
                    nums[i] = nums[j]


        return i+1
        
        