class Solution:
    def longestPalindrome(self, s: str) -> str:


        '''
        palindrone

        iterating through each char in s:
            expand from center and keep max length and indexes
        return string[i:j]
        '''

        def getPalindrome(l,r):
            nonlocal max_length, index
            while l >= 0 and r < n and s[l] == s[r]: # 
                l -= 1
                r += 1
            length = r - l - 1
            if length > max_length:
                max_length = length
                index = [l+1,r-1]


        n = len(s) # 5
        if n <= 1:
            return s
        max_length = 0 # 
        index = None #
        for i in range(len(s)-1): # babad. 1
            char = s[i]
            getPalindrome(i,i+1)
            getPalindrome(i,i)
    
        return s[index[0]:index[1]+1]
                























        # result = 0
        # word = ""

        # def expandCenters(i,j):
        #     while i > -1 and j < len(s) and s[i] == s[j]:
        #         i -= 1
        #         j += 1
        #     return (i+1, j-1)

        # for i in range(len(s)):

        #     oddlength = expandCenters(i,i)
        #     evenlength = None
        #     if i+1 < len(s):
        #         evenlength = expandCenters(i, i+1)
            
        #     if result < oddlength[1]-oddlength[0]+1:
        #         result = oddlength[1]-oddlength[0]+1
        #         word = oddlength
        #     if evenlength and result <  evenlength[1]-evenlength[0]+1:
        #         result = evenlength[1] - evenlength[0] +1
        #         word = evenlength

        # return s[word[0]:word[1]+1]
            
                


        # #     result = max(result, oddlength, evenlength)

        # # return result
    
            
                
    