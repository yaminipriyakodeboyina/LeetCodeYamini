class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        # if len(s3) != len(s1) + len(s2):
        #     return False
        # dp = [[False] * (len(s2)+1) for _ in range(len(s1)+1)]
        # for i in range(len(s1)+1):
        #     for j in range(len(s2)+1):
        #         if i ==0 and j ==0:
        #             dp[i][j] = True
        #         elif i==0:
        #             dp[i][j] = dp[i][j-1] and s2[j-1] == s3[i+j-1]
        #         elif j==0:
        #             dp[i][j] = dp[i-1][j] and s1[i-1] == s3[i+j-1]
        #         else:
        #             dp[i][j] = ((dp[i][j-1] and s2[j-1] == s3[i+j-1] )
        #             or (dp[i-1][j] and s1[i-1] == s3[i+j-1]))
        # return dp[len(s1)][len(s2)]
        

        def backtracking(i,j):
            if  i == len(s1) and j == len(s2):
                return True
            
            if memo[i][j] != None:
                return memo[i][j]
            result = False
            k = i+j
            if i < len(s1) and s1[i] == s3[k]:
                result = result or backtracking(i+1, j)

            
            if j < len(s2) and s2[j] == s3[k]:
                result = result or backtracking(i, j+1)
            
            
            memo[i][j] = result
            return result

        if len(s1) + len(s2) != len(s3) :
            return False
        memo = [[None]*(len(s2)+1) for _ in range(len(s1)+1)]
        return backtracking(0,0)


        