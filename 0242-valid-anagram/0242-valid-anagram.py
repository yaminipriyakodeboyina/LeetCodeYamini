class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
        if len(s) != len(t):
            return False
        count = {}

        for i in range(len(s)):
            count[s[i]] = count.get(s[i],0)+1
            count[t[i]] = count.get(t[i], 0)-1

        for key in count:
            if count[key] != 0:
                return False      
        return True
            
        '''

        if len(s) != len(t):
            return False

        countDict = {}

        for i in range(len(s)):
            countDict[s[i]] = countDict.get(s[i],0)+1
            countDict[t[i]] = countDict.get(t[i],0)-1

        for key in countDict:
            if countDict[key] != 0:
                return False      
        return True









        # sDict = {}
        # tDict= {}

        # for char in s:
        #     if char in sDict:
        #         sDict[char] += 1
        #     else:
        #         sDict[char] = 1
        # for char in t:
        #     if char in tDict:
        #         tDict[char] += 1
        #     else:
        #         tDict[char] = 1
            
        # if (len(sDict) != len(tDict)):
        #     return False

        # for k in sDict:
        #     if sDict.get(k,0) != tDict.get(k,0):
        #         return False
        # return True
