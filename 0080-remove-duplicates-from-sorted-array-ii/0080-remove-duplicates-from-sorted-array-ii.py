class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        i = 2

        for j in range(2, len(nums)): 
            if nums[i-2] != nums[j]:
                nums[i]=nums[j]
                i+=1
        return i

        # k = 2

        # for i in range(2, len(nums)):
        #     if nums[i] != nums[k - 2]:
        #         nums[k] = nums[i]
        #         k += 1 

        # return k



        # i = 0
        # count = 1
        # for j in range(len(nums)):
        #     if nums[i] != nums[j]:
        #         i+=1
        #         nums[i] = nums[j]
        #         count = 1
        #     elif j != 0:
        #         count+=1
        #         if count <= 2:
        #             i+=1
        #             nums[i] = nums[j]


        # return i+1
        
        