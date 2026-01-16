class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        def transform(s):
            index = {}
            newStr = []
            for i in range(len(s)):
                if s[i] not in index:
                    index[s[i]] = str(i)
                newStr.append(index[s[i]])
            return " ".join(newStr)
        return transform(s) == transform(t)
                

        

        