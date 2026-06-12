class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        '''
        1, 3, 4, 5, 1
        1, 3 [4,5, 1]
        [1,3,]4 [5,1]
        [1,3,4,5,1]
            3,4
            3+4
        for i range(n)

        def (i,j)
            for

        i, j
        n*n^2 = n^3

        60
        1, 3, 5, 1
        15+60
        1, 5, 1
        15+60+5
        def getMaxCoins(i,j)

        n^3 SC n^2
        '''
        
        def getMaxCoins(left , right):
            if left > right:
                return 0
            if (left, right) in dp:
                return dp[(left, right)]
            max_value = 0
            for i in range(left, right+1):
                coins = nums[left-1]*nums[i]*nums[right+1]
                coins += getMaxCoins(left, i-1) + getMaxCoins(i+1, right)
                max_value = max(max_value, coins)
            dp[(left, right)] = max_value
            return dp[(left, right)] 


        nums = [1] + nums + [1]
        dp ={}
        return getMaxCoins(1, len(nums)-2)



        





























        # '''
        # burst or not burst
        # recursion
        # memo
        # '''

        # nums = [1] + nums + [1]

        # @cache
        # def dfs(left, right):

        #     if left > right:
        #         return 0
            
        #     dp[(left, right)] = 0
        #     for i in range(left, right+1):
        #         coins = nums[left-1]*nums[i]*nums[right+1]
        #         coins += dfs(left , i-1) + dfs(i+1, right)
        #         dp[(left, right)] = max(dp[(left, right)], coins)
        #     return dp[(left, right)]

        # dp = {}
        # return dfs(1,len(nums)-2)