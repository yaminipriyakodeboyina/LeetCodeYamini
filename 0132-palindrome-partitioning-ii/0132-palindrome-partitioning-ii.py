from functools import cache
class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        def palidrome(word):
            return word == word[::-1] 

        @cache
        def recursion(start):
            if start == n:
                return -1
            result =float("inf")
            for end in range(start, n):
                if palidrome(s[start:end+1]):
                    result = min(result, 1+recursion(end+1))
            return result
        return recursion(0)
                    




    