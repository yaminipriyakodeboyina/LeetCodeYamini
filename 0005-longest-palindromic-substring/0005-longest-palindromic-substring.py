class Solution:
    def longestPalindrome(self, s: str) -> str:
        n= len(s)
        ans = [0,0]
        dp = [[False]*n for _ in range(n)]

        for i in range(n):
            dp[i][i] = True

        for i in range(n-1):
            if s[i] == s[i+1]:
                dp[i][i+1] = True
                ans = [i,i+1]

        for diff in range(2, n):
            for i in range(n-diff):
                j = i+diff
                dp[i][j] = (dp[i+1][j-1] and s[i] == s[j])
                if dp[i][j]:
                    ans = [i,j]
        i,j = ans
        return s[i:j+1]
        
        # def expandCenter(i,j):
        #     if i < 0 or j > len(s):
        #         return 0
        #     while (i>=0 and j<len(s)):
        #         if s[i] == s[j]:
        #             i -= 1
        #             j +=1
        #         else:
        #             break
        #     return j-i+1
        # ans = [0,0]
        # result = -1
        # for i in range(len(s)):
        #     oddLength = expandCenter(i,i)
        #     if result < oddLength:
        #         diff = oddLength//2 
        #         ans = [i-diff,i+diff]
        #         result = oddLength
        #     evenLength = expandCenter(i,i+1)
        #     if result < evenLength:
        #         diff = (evenLength//2) -1
        #         ans = [i-diff,i+diff]
        #         result = evenLength
        # # [a,b] = ans
        # return s[ans[0]:ans[1]+1]


                
        