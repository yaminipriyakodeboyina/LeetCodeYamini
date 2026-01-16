class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        def transform(s):
            index = {}
            newStr = []
            for i in range(len(s)):
                if s[i] not in index:
                    index[s[i]] = i
                newStr.append(str(index[s[i]]))
            print(s)
            print(" ".join(newStr))
            return " ".join(newStr)
        return transform(s) == transform(t)
                

        

        