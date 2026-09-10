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

        

        