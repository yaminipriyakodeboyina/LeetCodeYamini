class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []
        def palidrome(word):
            return word == word[::-1]

        def recursion(s, path):
            if not s:
                result.append(path)
            for i in range(1, len(s)+1):
                if palidrome(s[:i]):
                    recursion(s[i:], path+[s[:i]])
        recursion(s,[])
        return result

        
        