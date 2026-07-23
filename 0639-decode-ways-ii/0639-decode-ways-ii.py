class Solution:
    def numDecodings(self, s: str) -> int:

        '''
        1011
        1*2

        i+1 == 0
        
        i+1 == "*"
        * 1-9 
        result += 9*dp(i+2)


        i == *
            resturn 8*dp(i+1)

        i+1 != "*"
            10

        i== number

        *. 1- 9,2-6 - 15 0-9

        i == number
            dp(i+1)

        i+1 == *
            dp()
        i+1 = num. normal dou

        i ==*
            8*dp(i+1)

        i+1 == number

        i+1 == * (15)

        if s[0] == "0"
        
        '''
        @cache
        def dp(i):

            if i == len(s):
                return 1
            result = 0
            if s[i].isdigit():

                if s[i] == "0":
                    return result

                #if 1 <= int(s[i]) <= 9:
                result += dp(i+1)
                
                if i+1 < len(s) and s[i:i+2].isdigit():
                    if 10 <= int(s[i:i+2]) <= 26:
                        result += dp(i+2)
                elif i+1 < len(s) and s[i+1] == "*":
                    if s[i] == "1":
                        result += 9*dp(i+2)
                    elif s[i] == "2":
                        result += 6*dp(i+2) # 1,11,1*

            elif s[i] == "*":
                result += 9*dp(i+1)
                if i+1 < len(s) and s[i+1].isdigit(): # *1
                    if 0<= int(s[i+1]) <= 6:
                        result += 2*dp(i+2)
                    else:
                        result +=  dp(i+2)
                elif i+1<len(s) and s[i+1] == "*":
                    result += 15*dp(i+2) # 9
            return result % (10**9 + 7)

        return dp(0) 
        