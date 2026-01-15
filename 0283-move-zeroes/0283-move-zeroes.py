class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # z=0
        # while 0 in nums:
        #     nums.remove(0)
        #     z=z+1
        # for i in range(z):
        #     nums.append(0)

        reader = 0 
        writer = 0

        while reader < len(nums):
            if nums[reader] !=0:
                nums[writer] = nums[reader]
                writer += 1
            reader+=1

        while writer < len(nums):
            nums[writer] = 0
            writer+=1
        

