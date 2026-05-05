class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:

        '''
        binary search
        upper bound  <= k
        return k-nums[mid]+mid+1+mid
        '''
        # nums[mid] - nums[mid]+mid+1 - k + 1 

        left = 0
        right = len(arr)

        while left < right:
            mid = (left+right)//2 

            if arr[mid] - mid-1 < k :
                left = mid + 1
            else:
                right = mid
        return k+left # 2-1







        # def checkLowerBound(mid):
        #     if arr[mid] - (mid+1) < k:
        #         return False
        #     return True
        # left = 0
        # right = len(arr) -1
        # while left < right:
        #     mid = (left+right)//2

        #     if checkLowerBound(mid):
        #         right = mid
        #     else:
        #         left = mid+1
        # print(left)
        # return left+k