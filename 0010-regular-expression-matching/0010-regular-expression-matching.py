class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        '''
        s[i] == p[i]
        p[i] == "."
        * in p[i:i+2]

        recursion and backtracking

        backtrack
        base case is p==n and s==n

        first_match = p[j] == s[i] or p[j] =="."
            
        if p[j+1] == "*":
            backtracking(i,j+2) or first_match and backtracking(i+1,j)
        elif first_match:
            backtracking(i+1,j+1)
        '''
        # @cache
        # def backtracking(i,j): # 0,0
        #     if s_size == i and p_size == j: # 0==2, 0==2
        #         return True

        #     first_match = i < s_size and j < p_size and (p[j] == s[i] or p[j] == ".") # True

        #     if j+1 < p_size and p[j+1] == "*": # 1< 2
        #         return backtracking(i, j+2) or (first_match and backtracking(i+1, j))
        
        #     return first_match and backtracking(i+1, j+1)

        # s_size = len(s) # 2
        # p_size = len(p) # 2
 
        # return backtracking(0, 0) # 0,0

        # # TC: m*n  SC: m*n


        @cache
        def backtracking(i,j):
            if len(p) == j:
                return len(s) == i
            result = False
            first_match = i < len(s) and (s[i] == p[j] or p[j] == ".")
            result = first_match and backtracking(i+1,j+1)
            if result:
                return True

            if j+1 < len(p) and p[j+1] == "*":
                return backtracking(i, j+2) or (first_match and backtracking(i+1,j) )

            return result




        return backtracking(0,0)