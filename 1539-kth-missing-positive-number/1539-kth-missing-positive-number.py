class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:

        '''
        binary search
        upper bound  <= k
        return k-nums[mid]+mid+1+mid
        '''
        left = 0
        right = len(arr)

        while left < right:
            mid = (left + right) // 2

            missing = arr[mid] - mid - 1

            if missing >= k:
                right = mid
            else:
                left = mid + 1

        return left + k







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