class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        '''
        ? Single char
        * any chars

        *** *

        dp(i,j). returns match between s[i:] and p [j:]
        base case:
        j is exhasted and i is exhasted return True
        j is exhasted and i not exhasted return False

        s[i] == p[j]
        dp(i+1,j+1)

        p[j] == "?"
        dp(i+1,j+1)

        p[j] == "*" 2 choices
        dp(i+1,j)
        dp(i,j+1)

        memo 
        TC O(n^2)
        SC O(n^2)
        

        a*
        aaaaa

        aa
        a******

        ""
        ""
        '''

        @cache
        def dp(i,j):
            if len(p) == j:
                return i == len(s)

            result = False
            if (i < len(s) and (p[j] == s[i] or p[j] == "?")):
                result = dp(i+1,j+1)
            if result:
                return result

            if p[j] == "*":
                return (i < len(s) and dp(i+1,j)) or dp(i,j+1)
            
            return result
        
        
        if s == p:
            return True
        p1 = [] 

        for char in p:
            if len(p1) > 0 and char == "*" and p1[-1] == "*" :
                    continue
            p1.append(char)

        p = "".join(p1)
        return dp(0,0)


        '''
        s aa
        p *

        dp(0,0) True

dp(1,1) True


        '''

        



#         '''
#         aaaa
#         a?*
#         aa
#         a*

#         aa
#         a****

#         ""
#         *

#         match it i+1,j
#         don't match it i, j+1

#         bactracking

#         base
#         len(j) == len(pattern) 
#             return len(i) == len(string)

#             (i) is not out of bound

#             *
#     don't take      take

# dt      t           dt      t


# 2^m 

#         '''
#         def remove_duplicate_stars(p: str) -> str:
#             new_string = []
#             for char in p:
#                 if not new_string or char != "*":
#                     new_string.append(char)
#                 elif new_string[-1] != "*":
#                     new_string.append(char)
#             return "".join(new_string)
        
#         @cache
#         def backtracking(i,j):

#             if j == len(p): # 0!=3
#                 return i == len(s) # 0!=2

#             result = False
#             if i < len(s) and (s[i] == p[j] or p[j] == "?"):
#                 result = backtracking(i+1,j+1)
            
#             if result:
#                 return result

#             if p[j] ==  "*":
#                 result = (i<len(s) and backtracking(i+1,j)) or backtracking(i,j+1)
            
#             return result

        
#         p = remove_duplicate_stars(p)
#         return backtracking(0,0)


#         '''
#         aa
#         a*a
#         backtracking(0,0) True

 
#     backtracking(1,1) True


#  backtracking(2,1)
#  or
#   backtracking(1,2) True
#         '''
        