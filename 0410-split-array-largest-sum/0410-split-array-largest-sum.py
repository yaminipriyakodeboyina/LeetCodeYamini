class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        '''
        max  to sum(total)

        left = max_num
        total = sum(nums)
        def  isvalid(max_nums):
            sib_array =0
            curr_sum = 0
            for num in nums:
                if curr_sum + num > max_num:
                    curr_sum = num
                    subarray +=1
                elsE:
                 curr_summ += num
            retrun sub_array >= k
        while left <= right:
            max_num = (left+right)//2
            if isValid(max_num):
                right = mid
            else:
                left = mid -1
        return left
        '''

        def canSplit(max_num):
            sub_array = 1
            curr_sum = 0

            for num in nums:
                if curr_sum + num > max_num:
                    curr_sum = num
                    sub_array += 1
                else:
                    curr_sum += num
            return sub_array <= k




        left = max(nums)
        right = sum(nums)

        while left < right:
            mid = (left+right)//2

            if canSplit(mid):
                right = mid
            else:
                left = mid+1
        return left


        