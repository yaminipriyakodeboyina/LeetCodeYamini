class Solution:
    def isMatch(self, text: str, pattern: str) -> bool:
        text_length = len(text)
        pattern_length = len(pattern)

        @lru_cache(None)
        def backtracking(i, j):
            if j == pattern_length:
                return i == text_length

            first_match = (
                i < text_length and 
                (pattern[j] == text[i] or pattern[j] == ".")
            )
            result = False 
            if j + 1 < pattern_length and pattern[j + 1] == "*":
                result = result or (
                    backtracking(i, j + 2) or
                    (first_match and backtracking(i + 1, j))
                )

            return (first_match and backtracking(i + 1, j + 1)) or result

        return backtracking(0, 0)

















        
        # memo = {}

        # def backtracking(i,j):
        #     if (i,j) in memo:
        #         return memo[i,j]
            
        #     if j == len(pattern):
        #         ans = i == len(text)
        #     else:
        #         first_match = i < len(text) and j < len(pattern) and pattern[j] in {'.', text[i]}

        #         if j+1 < len(pattern) and pattern[j+1] == "*":
        #             ans  = backtracking(i,j+2) or first_match and backtracking(i+1, j)
        #         else:
        #             ans = first_match and backtracking(i+1, j+1)
        #     memo[i,j] = ans
        #     return memo[i,j]
        # return backtracking(0,0)

    
