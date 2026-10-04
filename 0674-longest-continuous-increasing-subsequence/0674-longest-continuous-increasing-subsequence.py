class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:


        '''

        2,6,4,7,3,8
        2,4,7,8 < longest subsequence


        2 6 4 7 3 8

        i    ans         anchor
        0    1              0
        1    2              0                  
        2    1              2
        3.   2              2
        4.   1              4
        5    2              4



        2,3 ,7,8

        O(n^2)

        2378

        logn

        O(nlogn)

        O(n)

        1,1,2,43,3,3,4,5

        1-1
        2-1
        3-1
        4

        2,2,3,4,7,5

        iterate over the nums:
            nums[i-1] >= nums[i]:
                anchor = i
            result = max(result, i-anchor+1)
        return result

        left = 0
        iterate over the nums:
            nums[i-1] >= nums[i]:
                left  i
            result = 
        tc O(n)
        sc O(1)
        '''

        left = 0

        n = len(nums)
        result = 0
        for i in range(n):

            if i > 0 and nums[i-1] >= nums[i]:
                left = i
            result = max(result,i-left+1)
        return result


        # i   left    result
        # 0   0          1
        # 1   0          2
        # 2   0          3
        # 3   3          1
        # 4   3          2


        