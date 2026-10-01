class Solution:
    def canJump(self, nums: List[int]) -> bool:



        '''

        1,1,2,3

        1,0,2,3

        1,0,23

        max_so_far = 0
        iterate over the nums:
            max of max_so_far and current
            if max_so_far >= n-1:
                return True
            if max_so_far == i
            return False
        return True

        Time complexity O(n)
        space complexity O(1)
        '''


            
        # max_so_far = 0
        # n = len(nums)
        # for i in range(len(nums)):

        #     max_so_far = max(max_so_far, nums[i]+i)

        #     if max_so_far >= n-1:
        #         return True
        #     elif max_so_far <= i:
        #         return False

        # return True

        # farthest = 0
        # target = len(nums)-1
        # for i in range(len(nums)):

        #     if i > farthest:
        #         return False
            
        #     farthest = max(farthest, nums[i]+i)

        #     # if farthest >= target:
        #     #     return True
        # return True
        # n = len(nums)

        # last_pos = n-1
        # for i in range(n-1,-1,-1):
        #     if i+nums[i] >= last_pos:
        #         last_pos = i
        # return last_pos == 0


        n = len(nums)

        farthest = 0

        target = n-1
        for i in range(n):
            if i > farthest:
                return False
            farthest = max(farthest, nums[i]+i)

            if farthest >= target:
                return True
        return True
        '''

        1,1,2,3

        max_so_far  i   nums[i]+i   
        0           
        1           0       1
        2           1       2      
        4           2.      4
        6           3       6    

        '''
            

       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
        '''
        farthest = 0

        for i in range(len(nums)):
            farthest = max(nums[i], farthest)
            if farthest >= len(nums)-1:
                return True
            elif farthest <= 0:
                return False
        
        # # '''

        # # farthest = 0

        # # for i in range(len(nums)):
        # #     farthest = max(nums[i], farthest-1)
        # #     if farthest >= len(nums)-1-i:
        # #         return True
        # #     elif farthest <= 0:
        # #         return False
        # lastpos = len(nums)-1
        # for i in range(len(nums)-1, -1, -1):
        #     if i+nums[i] >= lastpos:
        #         lastpos = i
        # return lastpos == 0

        '''
        1.....

        iterate over the nums:
        end = max(max, end)
        if end >= len(nums)


        0   1   2   3
        0   0   0   0

        1   1   1   1

        1   

        end = 0
        while 
        end = max(end, index+nums[index])
        if end > n:
            return true

        nums[1] 
        '''
        # end = 0
        # for i in range(len(nums)):
        #     end = max(end, i+nums[i])
        #     if end >= len(nums):
        #         return True
        # return False

        # n = len(nums)
        # end = 0
        # for i in range(n):
        #     end  = max(end, nums[i]+ i)
        #     if end >= n-1:
        #         return True
        #     elif end <= i:
        #         return False
        # return False
        n = len(nums)
        cur_far = 0

        for i in range(n):
            cur_far = max(cur_far, nums[i]+i)
            if cur_far >= n-1:
                return True
            elif cur_far <= i:
                return False
        return False