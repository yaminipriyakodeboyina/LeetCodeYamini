class Solution:
    def isMatch(self, text: str, pattern: str) -> bool:

        '''
        backtracking with cache

        1. we start with i=0, j=0
        2. if p[j] and s[i] matches backtracking with i+1, j+1
        3. p[i] == .  matches backtracking with i+1, j+1
        4. j+1 == "*"  1. bactracking i, j+2 2. bactkracking i+1 
        '''

        text_length = len(text)
        pattern_length = len(pattern)

        @cache
        def backtracking(i,j):

            if j == pattern_length:
                return i == text_length

            first_match = i < text_length and j < pattern_length and (pattern[j] == text[i] or pattern[j] == ".")

            if j+1 < pattern_length and pattern[j+1] == "*":
                return backtracking(i, j+2) or (first_match and backtracking(i+1, j))

            return first_match and backtracking(i+1,j+1)

        return backtracking(0,0)
       

