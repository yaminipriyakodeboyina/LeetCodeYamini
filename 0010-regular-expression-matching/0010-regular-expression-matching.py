class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        '''
        s p

        s[i] == p[i]
        p[i] == "."

             a*
        take    don't take
    
        c*c*c*c*
        cc

        c*c*
        abc
        O(2^m)

        def dp(i, j):
            base
            if len(j) == len(p):
                return len(i) == len(s)

            match the lower char or "."
                    if yes rrtuen True
            result check j+1 "*" - take it or not , choose one and so call cursively

            return resul;y


        dp(0,0)

        '''

        @cache
        def dp(i,j):

            if j == len(p): #  0==2
                return i == len(s)

            char_match  =  i < len(s)  and (s[i] == p[j] or p[j] == ".") 

            if j+1 < len(p) and p[j+1] == "*":
                return dp(i,j+2) or (char_match and dp(i+1, j))
            
            return char_match and dp(i+1,j+1)

        return dp(0,0)

        '''
        a*
        aa

                dp(0,0)
            dp(1,1)    dp(0,2)     dp(1,0)
                                    dp(2,0)
                                    dp(2,2)

        dp(0,0) 
        dp(1,1)

        dp(0,2) False

        dp(1,0) True

        dp(2,0)
        dp(2,2) True



        a*
        ""
        dp(0,0)
        dp(0,2) True
        dp()

        

        a*
        abc
        '''












        # '''
        # s[i] == p[i]
        # p[i] == "."
        # * in p[i:i+2]

        # recursion and backtracking

        # backtrack
        # base case is p==n and s==n

        # first_match = p[j] == s[i] or p[j] =="."
            
        # if p[j+1] == "*":
        #     backtracking(i,j+2) or first_match and backtracking(i+1,j)
        # elif first_match:
        #     backtracking(i+1,j+1)
        # '''
        # # @cache
        # # def backtracking(i,j): # 0,0
        # #     if s_size == i and p_size == j: # 0==2, 0==2
        # #         return True

        # #     first_match = i < s_size and j < p_size and (p[j] == s[i] or p[j] == ".") # True

        # #     if j+1 < p_size and p[j+1] == "*": # 1< 2
        # #         return backtracking(i, j+2) or (first_match and backtracking(i+1, j))
        
        # #     return first_match and backtracking(i+1, j+1)

        # # s_size = len(s) # 2
        # # p_size = len(p) # 2
 
        # # return backtracking(0, 0) # 0,0

        # # # TC: m*n  SC: m*n

        # '''
        # abc
        # ab*c*d*

        # abc
        # a.c

        # abc
        # a.*c

        # abc
        # a.*
        # '''
        # @cache
        # def backtracking(i,j):
        #     if len(p) == j:
        #         return len(s) == i
        #     result = False
        #     first_match = i < len(s) and (s[i] == p[j] or p[j] == ".")
        #     result = first_match and backtracking(i+1,j+1)
        #     if result:
        #         return True

        #     if j+1 < len(p) and p[j+1] == "*":
        #         return backtracking(i, j+2) or (first_match and backtracking(i+1,j) )

        #     return result




        # return backtracking(0,0)