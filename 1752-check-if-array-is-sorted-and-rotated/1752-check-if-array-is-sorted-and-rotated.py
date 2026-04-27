class Solution:
    def check(self, nums: List[int]) -> bool:

        # 3,4,5,1,2
        '''
        drop =0
        for i in range(len(nums)-1):
            if nums[i] > nums[i+1]:
                drop +=1
                if drop > 1:
                    return false
        if nums[0] < nums[-1]:
            drop +=1
        return drop <=1


        '''

        drop =0
        for i in range(len(nums)-1):
            if nums[i] > nums[i+1]:
                drop +=1
                if drop > 1:
                    return False
        if nums[0] < nums[-1]:
            drop +=1
        return drop <=1













        # # drop =0
        # # for i in range(len(nums)-1):
        # #     if nums[i] > nums[i+1]:
        # #         drop +=1
        # #     if drop > 1:
        # #         return False

        # # if nums[0] < nums[-1]:
        # #     drop +=1
        # # return drop <=1


        # drop = 0 # 2,1,3,4
        # for i in range(len(nums)-1):

        #     if nums[i+1] < nums[i]:
        #         drop +=1 # drop = 1

        #     if drop > 1:
        #         return False
        # if nums[0] < nums[-1]:
        #     drop+=1 # 2
        # return drop <= 1


        
        # drop = 0
        # for i in range(len(nums)-1):
        #     if nums[i] > nums[i+1]:
        #         drop += 1
        #     if drop > 1:
        #         return False
        # if nums[0] < nums[-1]:
        #     drop +=1
        # return drop <=1
        
            