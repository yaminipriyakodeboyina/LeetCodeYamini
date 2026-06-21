class Solution:
    def partition(self, s: str) -> List[List[str]]:

        def palindrome(word):
            return word == word[::-1]
        def backtracking(start):
            if start == n:
                return [[]]
            result = []
            for end in range(start+1, n+1):
                if palindrome(s[start:end]):
                    prefix = s[start:end]
                    for rest in backtracking(end):
                        result.append([prefix[:]]+rest)

            return result
                        
        n = len(s)
        return backtracking(0)









        
        # n = len(s)
        # def palidrome(word):
        #     return word == word[::-1]

        # def recursion(start):
        #     if start==n:
        #         return [[]]
        #     result = []
        #     for end in range(start, n):  
        #         if palidrome(s[start:end+1]):
        #             prefix = s[start:end+1]
        #             for rest in recursion(end+1):
        #                 print(prefix,rest)
        #                 result.append([prefix]+rest)
        #     return result
        
        # return recursion(0)

        
        