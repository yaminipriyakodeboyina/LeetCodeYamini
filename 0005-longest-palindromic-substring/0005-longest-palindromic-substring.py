class Solution:
    def longestPalindrome(self, s: str) -> str:
       

        result = 0
        word = ""

        def expandCenters(i,j):
            while i > -1 and j < len(s) and s[i] == s[j]:
                i -= 1
                j += 1
            return (i+1, j-1)

        for i in range(len(s)):

            oddlength = expandCenters(i,i)
            evenlength = None
            if i+1 < len(s):
                evenlength = expandCenters(i, i+1)
            
            if result < oddlength[1]-oddlength[0]+1:
                result = oddlength[1]-oddlength[0]+1
                word = oddlength
            if evenlength and result <  evenlength[1]-evenlength[0]+1:
                result = evenlength[1] - evenlength[0] +1
                word = evenlength

        return s[word[0]:word[1]+1]
            
                


        #     result = max(result, oddlength, evenlength)

        # return result
    
            
                
    