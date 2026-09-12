class Solution:
    def minScoreTriangulation(self, values: List[int]) -> int:

        '''
        dp(i,j) min possible value with range i,j

        left, right inclusive

        left>right

        def dp(left, right):
            if left > right:
                return 0

            score = dp(left)

        dp(0,n-1)
        '''
        @cache
        def dp(left, right):
            if left+1 == right:
                return 0
            result = float("inf")
            for k in range(left+1, right):
                area = nums[k]*nums[left]*nums[right] + dp(left,k) + dp(k,right)
                result = min(result, area)
            return result

        n = len(values)
        nums = values        
        return dp(0,n-1)

















        # '''
        # 0,1,2...n-1,0,1
        # 2,....n-1,1,0

        # 0,1,2. 2,3,4


        # '''

        # # @cache
        # # def getScore(left, right):
        # #     if right-left < 2:
        # #         return 0
        # #     min_val = float("inf")
        # #     for k in range(left+1, right):
        # #         total = getScore(left,k)
        # #         total+= (values[left]*values[k]*values[right])
        # #         total += getScore(k, right)
        # #         min_val = min(min_val, total)

        # #     return min_val

        # # return getScore(0, len(values)-1)
