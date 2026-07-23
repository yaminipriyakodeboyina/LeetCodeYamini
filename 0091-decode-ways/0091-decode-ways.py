class Solution:
    def numDecodings(self, s: str) -> int:

        '''
        303

        106

        single or double digit
        dp(i).  count s[i:]
        i == len(s):
            return 1

        if i+1 == 0:
            int(s[i:i+2]) > 26:
                return 0
            else:
                dp(i+2)
        single: 0<int(s[i]) <=0
            dp(i+1)

        double
            if doubledit <= 26:
                dp(i+2)
        return sum


        double
            if doubledit <= 26:
                dp(i+2)

        i+1 == 0:
        retrun result

        single: 0<int(s[i]) <=0
            dp(i+1)
        return result

        0
        O(n).  with memo time comeplexity
        O(n).  space with memo

        O(2^n) without memi
        O(n). space for recursion stack
        1003
        '''

        @cache
        def dp(i):
            if i == len(s):
                return 1
            result = 0

            # double
            if  i < len(s)-1 and  10 <= int(s[i:i+2]) <= 26:
                result += dp(i+2)

                if s[i+1] == "0":
                    return result
            
            # single
            if 1 <= int(s[i]) <= 9:
                result+=dp(i+1)

            return result

        if not s:
            return 0
        if s and s[0] == "0":
            return 0

        return dp(0)

        '''
        0
        i       result              
        0       dp(2)
        2       

        1003. - 4  
        dp(0)  return 0
dp(2) return 0

result = 0

        12.  - n = 2

        dp(0) return 1+1 =2

dp(2) return 1          dp(1)  1.       
                            dp(2). 1

dp(1) = dp(2)

dp(0) = dp(0)+dp(1) = 1+1 =2 <- result
    


        '''








        # '''
        # @cache
        # def findCount(i):
        #     if i >= n:
        #         return 1
            
        #     num = 0
        #     ans = 0
        #     num = int(s[i])

        #     if 1 <= num <= 9:
        #         ans += findCount(i+1)

        #     num = int(s[i:i+2])

        #     if 10 <= num <= 26:
        #         ans += findCount(i+2)

        #     return ans

            




        # n = len(s)
        # return findCount(0)
        # '''

        # @cache
        # def findCount(i):
        #     if i >= n:
        #         return 1
            
        #     num = 0
        #     ans = 0
        #     num = int(s[i])

        #     if 1 <= num <= 9:
        #         ans += findCount(i+1)

        #     num = int(s[i:i+2])

        #     if 10 <= num <= 26:
        #         ans += findCount(i+2)

        #     return ans


            
        # n = len(s)
        # return findCount(0)

        # '''
        # dp = [0]*n+1
        # dp[0] = 1
        # dp [1] = 1 if int(s[i-1]) != 0 else 0

        # for i in range(2, n+1):
            
        #     if int(s[i-1]) != 0:
        #         dp[i] = dp[i-1]
            
        #     if 10 <= int(s[i-2:i]) <= 26:
        #         dp[i] += dp[i-2] 

        
        # '''



















        # '''
        # 11106
        # REBOCTT

        # if there is string return 0
        # decode return 0
        # return the value

        # dynamic programing
        # memo
        # 1 25
        # n = len(s)
        # word = ""
        # @cache
        # def findString(i):
        #     if i >= n:
        #         count+=1
        #         return 1

        #     ans = 0
        #     word = word.append(char(ord('A')+int(s[i])))
        #     ans += findString(i+1)
        #     word.pop()

        #     if s[i] != 0 and i+1 < n:
        #         num = (int(s[i])*10)+int(s[i+1])
        #         if 10 <= num <= 26:
        #         word = word.append(char(ord('A')+int(num)))
        #         ans+= findString(i+2)
        #         word.pop()
        #     return ans

        # '''







       
        
        # # def findString(i):
        # #     if i >= n:
        # #         return memo[n]
        # #     if memo[i] != None:
        # #         return memo[i]
        # #     ans = 0
        # #     num = int(s[i])
        # #     if 1 <= num <= 9: 
        # #         ans += findString(i+1)

        # #     if s[i] != 0 and i+1 < n:
        # #         num = (int(s[i])*10)+int(s[i+1])
        # #         if 10 <= num <= 26:
        # #             ans += findString(i+2)
        # #     memo[i] = ans
        # #     return ans
        
        # # n = len(s)
        # # memo = [None]*(n+1)
        # # memo[n] = 1
        # # return findString(0)




        # # @cache
        # # def findString(i):
        # #     if i >= n:
        # #         return 1

        # #     ans = 0
        # #     num = int(s[i])
        # #     if 1 <= num <= 9: 
        # #         ans += findString(i+1)

        # #     if s[i] != 0 and i+1 < n:
        # #         num = (int(s[i])*10)+int(s[i+1])
        # #         if 10 <= num <= 26:
        # #             ans += findString(i+2)
        # #     return ans
        
        


        