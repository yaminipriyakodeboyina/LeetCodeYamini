class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        '''
        two pointer

        lead = follow = 0

        while lead < len(nums):
            if nums[lead] != 0:
                nums[lead] , nums[follow] = nums[follow], nums[lead]
                follow += 1
        return nums
        '''

        lead = follow = 0

        while lead < len(nums):
            if nums[lead] != 0:
                nums[lead] , nums[follow] = nums[follow], nums[lead]
                follow += 1
            lead+=1
        return nums




        # i = j =0

        # while j < len(nums):
        #     while i < len(nums) and nums[i] != 0:
        #         i +=1
        #         if j<i:
        #             j=i
        #     if j < len(nums) and nums[j] != 0:
        #         nums[i], nums[j] = nums[j], nums[i]
        #     j += 1




            







        # # # z=0
        # # # while 0 in nums:
        # # #     nums.remove(0)
        # # #     z=z+1
        # # # for i in range(z):
        # # #     nums.append(0)

        # # reader = 0 
        # # writer = 0

        # # while reader < len(nums):
        # #     if nums[reader] !=0:
        # #         nums[writer] = nums[reader]
        # #         writer += 1
        # #     reader+=1

        # # while writer < len(nums):
        # #     nums[writer] = 0
        # #     writer+=1
        

