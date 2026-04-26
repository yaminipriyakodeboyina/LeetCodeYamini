class Solution:
    def isMatch(self, text: str, pattern: str) -> bool:
        memo = {}

        def backtracking(i,j):
            if (i,j) in memo:
                return memo[i,j]
            
            if j == len(pattern):
                ans = i == len(text)
            else:
                first_match = i < len(text) and j < len(pattern) and pattern[j] in {'.', text[i]}

                if j+1 < len(pattern) and pattern[j+1] == "*":
                    ans  = backtracking(i,j+2) or first_match and backtracking(i+1, j)
                else:
                    ans = first_match and backtracking(i+1, j+1)
            memo[i,j] = ans
            return memo[i,j]
        return backtracking(0,0)

    
