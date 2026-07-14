class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        '''
        aaaa
        a?*
        aa
        a*

        aa
        a****

        ""
        *

        match it i+1,j
        don't match it i, j+1

        bactracking

        base
        len(j) == len(pattern) 
            return len(i) == len(string)

            (i) is not out of bound

            *
    don't take      take

dt      t           dt      t


2^m 

        '''
        def remove_duplicate_stars(p: str) -> str:
            new_string = []
            for char in p:
                if not new_string or char != "*":
                    new_string.append(char)
                elif new_string[-1] != "*":
                    new_string.append(char)
            return "".join(new_string)
        
        @cache
        def backtracking(i,j):

            if j == len(p): # 0!=3
                return i == len(s) # 0!=2

            result = False
            if i < len(s) and (s[i] == p[j] or p[j] == "?"):
                result = backtracking(i+1,j+1)
            
            if result:
                return result

            if p[j] ==  "*":
                result = (i<len(s) and backtracking(i+1,j)) or backtracking(i,j+1)
            
            return result

        
        p = remove_duplicate_stars(p)
        return backtracking(0,0)


        '''
        aa
        a*a
        backtracking(0,0) True

 
    backtracking(1,1) True


 backtracking(2,1)
 or
  backtracking(1,2) True
        '''
        