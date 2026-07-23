class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        '''

        s1  -- abc
        s2  =  aef

        s3-  abecf
            adbdfc

        dp(i,j).  s3[i+j:].  s1[i:] and s[j:]

        i = 0
        j =0

        i = 1
        j = 2

        0
        0,1
        base case i+j == len(s3)
         s3. i+j
        result = False
        s3[i+j] == s1[i]
            result = dp(i+1,j)
        if result:
            return result
        s3[i+j] == s2[j]:
            result dp(i,j+1)
        return result


        s3[i+j]

        without memo TC O(2^(mn)). sc O(mn)
        with memo TC O(mn).  SC O(mn)

        abc i = 3
        def j= 0
        abcd

        '''

        @cache
        def dp(i,j):

            if len(s3) == i+j: # 1 
                return len(s1) == i and len(s2) == j
            result = False
            if i < len(s1) and s1[i] == s3[i+j]:
                result = dp(i+1,j)
            if result:
                return result

            if j < len(s2) and s2[j] == s3[i+j]:
                result = dp(i,j+1)

            return result

        # if len(s1)+len(s2) != len(s3):
        #     return False

        return dp(0,0)


        '''
        s1 ""
        s2 ""
        s3 a.  return False

        s1 = ab
        s2 = de
        s3 = adeb

        i       j       s1[i]       s2[j]       s3[i+j]     i+j         len(s3)
        0       0       a           d               a       0               4
        1       0       b           d               d       1               4    
        1       1       b           e               e       2               4  
        1       2       b           na              b       3               4
        2       2       na          na              na      4                4

 
        dp(0,0) True
dp(1,0)
dp(1,1)
dp(1,2)
dp(2,2)
    result = True
        
        '''
    








        # # if len(s3) != len(s1) + len(s2):
        # #     return False
        # # dp = [[False] * (len(s2)+1) for _ in range(len(s1)+1)]
        # # for i in range(len(s1)+1):
        # #     for j in range(len(s2)+1):
        # #         if i ==0 and j ==0:
        # #             dp[i][j] = True
        # #         elif i==0:
        # #             dp[i][j] = dp[i][j-1] and s2[j-1] == s3[i+j-1]
        # #         elif j==0:
        # #             dp[i][j] = dp[i-1][j] and s1[i-1] == s3[i+j-1]
        # #         else:
        # #             dp[i][j] = ((dp[i][j-1] and s2[j-1] == s3[i+j-1] )
        # #             or (dp[i-1][j] and s1[i-1] == s3[i+j-1]))
        # # return dp[len(s1)][len(s2)]
        

        # def backtracking(i,j):
        #     if  i == len(s1) and j == len(s2):
        #         return True
            
        #     if memo[i][j] != None:
        #         return memo[i][j]
        #     result = False
        #     k = i+j
        #     if i < len(s1) and s1[i] == s3[k]:
        #         result = result or backtracking(i+1, j)

            
        #     if j < len(s2) and s2[j] == s3[k]:
        #         result = result or backtracking(i, j+1)
            
            
        #     memo[i][j] = result
        #     return result

        # if len(s1) + len(s2) != len(s3) :
        #     return False
        # memo = [[None]*(len(s2)+1) for _ in range(len(s1)+1)]
        # return backtracking(0,0)


        