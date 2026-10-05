class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        '''
        5,2,6,7,1,9

        5,6,7,9

        1,6,7,9

        Time complexity O(nlogn)
        space complexity O(n)

        '''
        def insertPosition(target):
            left  = 0
            right = len(increasing) - 1

            while left <= right:
                
                mid = (left+right) // 2

                if increasing[mid] < target:
                    left = mid + 1
                elif increasing[mid] > target:
                    right = mid - 1
                else:
                    return mid
            return left



        increasing = []

        for i in range(len(nums)):
            index = insertPosition(nums[i])

            if index == len(increasing):
                increasing.append(nums[i])
            else:
                increasing[index] = nums[i]

        return len(increasing)


        '''
        5,2,1,7,8

        [1]*n

        dp[i] = max(dp[j]+1, dp[i])

        '''
        # n = len(nums)
        # dp = [1] * n
        
        # for i in range(1,n):
        #     for j in range(0, i):
        #         if nums[j] < nums[i]:
        #             dp[i] = max(dp[i], dp[j]+1)

        # return max(dp)

        '''
        Time complexity O(n^2)
        Space comnplexity O(n)
        '''


        '''
        2   3   7   18

        0   1   2   3

        increasing monotonic stack
        iterate over the nums
            index = lowe_bound on the stack
            replace the value in index
        return len(stack)
        '''


            

        

        