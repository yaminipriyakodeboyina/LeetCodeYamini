class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:



        '''
        k non empty subarrays

        largest sum of any subarray is minimized

        minimizing the maximum

        left = max(nums)

        right sum(nums)

        can skpit
        sum

        split = 1
        iterate over the nums
            total + nums[i]

            if total > mid:
                toatl=mid
                split+=1
        retrun split <= k

        
        '''


        # left = maX()

        # '''
        # nums = [1,2,3,4, 5] 6, 4, 5
        # 15

        # 0 

        # left = 0 
        # rigt = sum(nums)

        # while left < right:

        #     mid = (left+right)//2

        # largestsum if k is valid:  (splits<=k)
        #     right = mid
        # else:
        #     left = mid+1            (splits>k)

        # return left

        # '''
        def canSplit(max_sum): # 7
            split = 1 # 3
            total = 0

            for num in nums: # 6, 7, 
                if total+num <= max_sum:
                    total += num
                else:
                    total = num
                    split += 1

                    # if split > k:
                    #     return False
            return split<=k
            
        left = max(nums)
        right = sum(nums)

        while left < right:
            mid = (left+right) // 2

            if canSplit(mid):
                right = mid
            else:
                left = mid + 1 # 6

        return left




















        # # '''
        # # max  to sum(total)

        # # left = max_num
        # # total = sum(nums)
        # # def  isvalid(max_nums):
        # #     sib_array =0
        # #     curr_sum = 0
        # #     for num in nums:
        # #         if curr_sum + num > max_num:
        # #             curr_sum = num
        # #             subarray +=1
        # #         elsE:
        # #          curr_summ += num
        # #     retrun sub_array >= k
        # # while left <= right:
        # #     max_num = (left+right)//2
        # #     if isValid(max_num):
        # #         right = mid
        # #     else:
        # #         left = mid -1
        # # return left
        # # '''

        # # def canSplit(max_num):
        # #     sub_array = 1
        # #     curr_sum = 0

        # #     for num in nums:
        # #         if curr_sum + num > max_num:
        # #             curr_sum = num
        # #             sub_array += 1
        # #         else:
        # #             curr_sum += num
        # #     return sub_array <= k




        # # left = max(nums)
        # # right = sum(nums)

        # # while left < right:
        # #     mid = (left+right)//2

        # #     if canSplit(mid):
        # #         right = mid
        # #     else:
        # #         left = mid+1
        # # return left


        