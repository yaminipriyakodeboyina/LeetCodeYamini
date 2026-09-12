class Solution:
    def maxCoins(self, nums: List[int]) -> int:

        @cache
        def dp(left, right):
            if left+1 == right:
                return 0
            result = float("-inf")
            
            for k in range(left+1, right):
               coins = dp(left,k) + (nums[left]*nums[k]*nums[right]) + dp(k,right)
               result = max(result, coins)
            return result


        
        nums = [1] + nums +[1]
        n = len(nums)

        return  dp(0, n-1)


        # '''

        # 2,4,1,6,1

        # 3,1

        # 23

        # dp(0, n). max profit
        #     2
        #     1,0,1,3,4,5,1
        # 3,5,2

        # 15
        # 10
        # 5
        # 30
        # 3,5,2
        # 3,2
        # 3
        # 2

        # 3,5,2
        # 3,5,2
        # 3,5,2


        # nums[i-1]*num[i]*nums[i+1]

        # dp()
        # '''


        # # '''
        # # nums = add1 in begin and end

        # # i,k,j

        # # i+1 = j
        # # 1,2,4,2,1
        # # 1,3
        


        # # '''
        # # @cache
        # # def dp(i,j):
        # #     if i+1 == j:
        # #         return  0
        # #     result = float("-inf")
        # #     for k in range(i+1, j):
        # #         result = max(result, dp(i,k)+dp(k,j)+(nums[i]*nums[k]*nums[j]))
        # #     return result



        # # nums = [1] + nums + [1]
        # # return dp(0,len(nums)-1)



        # # # '''
        # # # 0  to n-1
        
        # # # ith baloon
        # # # num[i-1]*num[i]*nums[i+1]
        # # # dupliate nums- yes
        # # # numbers - n0


        # # # 232
        # # # 232 - 2*3*2 = 12
        # # # 22 - 2*2 = 4
        # # # 2 -2 = 12+4+2 = 18

        # # # 232 - 6
        # # # 23 -6
        # # # 3. = 6+6+3 = 15

        # # # 12321
        # # # 01234

        # # # solve(0,1) 1*2*1 solve(1,4)

        # # # 01              1234
        # # # 1*2             2321
        # # #                    1*2*1
        # # #                 2*3*2
        # # #                 1,2,3
        # # #                 solve(1,2) solve()
        # # #                 1,2,3 solve(2,3,4) - (3,2,1)
        
        

        # # # '''
        
        # # # def burstballons(left, right):

        # # #     if left+1 == right:
        # # #         return 0
        # # #     max_val = 0
        # # #     best = None
        # # #     for i in range(left+1, right):
        # # #         total = burstballons(left,i)
        # # #         total += burstballons(i, right)
        # # #         total += (nums[left] * nums[i] * nums[right])

        # # #         if max_val < total:
        # # #             max_val = total
        # # #             best = i
        # # #     memo[(left,right)] = i
        # # #     path.append(best)
        # # #     return max_val

        # # # nums = [1] + nums + [1]
        # # # memo = {}
        # # # path = []

        # # # result = burstballons(0, len(nums)-1)
        # # # print(path)
        # # # return result

        # # # '''
        # # # 0,5

        # # # Time complexity: https://chatgpt.com/share/6a5859c9-7434-83e8-8c2d-561e4148dddb

        # # # without memo
        # # # T(n) = sigma T(k) + T(n-k-1)
        # # #      k = 0 to n-1
        # # #     = 2(T[0]+T[1]...T[n-1])
            
        # # # T(n-1) = 2(T(0)+T(1)...T(n-2))
        # # # T(n) = T(n-1) + 2T(n-1)
        # # # T(n) = 3T(n-1)
        # # # 3^n
        # # # space : recursion stack O(n)



        # # # with memo n(n^2) = n^3
        # # # space n^2



        # # # '''
























        # # # # '''
        # # # # 1, 3, 4, 5, 1
        # # # # 1, 3 [4,5, 1]
        # # # # [1,3,]4 [5,1]
        # # # # [1,3,4,5,1]
        # # # #     3,4
        # # # #     3+4
        # # # # for i range(n)

        # # # # def (i,j)
        # # # #     for

        # # # # i, j
        # # # # n*n^2 = n^3

        # # # # 60
        # # # # 1, 3, 5, 1
        # # # # 15+60
        # # # # 1, 5, 1
        # # # # 15+60+5
        # # # # def getMaxCoins(i,j)

        # # # # n^3 SC n^2
        # # # # '''
        
        # # # # def getMaxCoins(left , right):
        # # # #     if left > right:
        # # # #         return 0
        # # # #     if (left, right) in dp:
        # # # #         return dp[(left, right)]
        # # # #     max_value = 0
        # # # #     for i in range(left, right+1):
        # # # #         coins = nums[left-1]*nums[i]*nums[right+1]
        # # # #         coins += getMaxCoins(left, i-1) + getMaxCoins(i+1, right)
        # # # #         max_value = max(max_value, coins)
        # # # #     dp[(left, right)] = max_value
        # # # #     return dp[(left, right)] 


        # # # # nums = [1] + nums + [1]
        # # # # dp ={}
        # # # # return getMaxCoins(1, len(nums)-2)

        # # # # # TC O(n^3)  SC O(n^2)



        





























        # # # # # '''
        # # # # # burst or not burst
        # # # # # recursion
        # # # # # memo
        # # # # # '''

        # # # # # nums = [1] + nums + [1]

        # # # # # @cache
        # # # # # def dfs(left, right):

        # # # # #     if left > right:
        # # # # #         return 0
            
        # # # # #     dp[(left, right)] = 0
        # # # # #     for i in range(left, right+1):
        # # # # #         coins = nums[left-1]*nums[i]*nums[right+1]
        # # # # #         coins += dfs(left , i-1) + dfs(i+1, right)
        # # # # #         dp[(left, right)] = max(dp[(left, right)], coins)
        # # # # #     return dp[(left, right)]

        # # # # # dp = {}
        # # # # # return dfs(1,len(nums)-2)