class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sDict = {}
        tDict= {}

        for char in s:
            if char in sDict:
                sDict[char] += 1
            else:
                sDict[char] = 1
        for char in t:
            if char in tDict:
                tDict[char] += 1
            else:
                tDict[char] = 1
            
        if (len(sDict) != len(tDict)):
            return False

        for k in sDict:
            if sDict.get(k,0) != tDict.get(k,0):
                return False
        return True
