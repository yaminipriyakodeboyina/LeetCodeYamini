class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        '''
        t is a anagra of s

        O(t*s)

        O(s + t)

        iterate over the s chars
            build dict

        iterate over the t chars
            decrement s chars
            if s[char] < 0:
                return False
        iterate over s dict:
        if s[char] > 0
            return False
        '''

        ns = len(s)
        nt = len(t)
        sdict = defaultdict(int)

        for char in s:
            sdict[char] += 1

        for char in t:
            sdict[char] -= 1

            if sdict[char] < 0:
                return False
        
        for char in sdict:
            if sdict[char] > 0:
                return False
        return True
                

        












        # '''
        # if len(s) != len(t):
        #     return False
        # count = {}

        # for i in range(len(s)):
        #     count[s[i]] = count.get(s[i],0)+1
        #     count[t[i]] = count.get(t[i], 0)-1

        # for key in count:
        #     if count[key] != 0:
        #         return False      
        # return True
            
        # '''

        # if len(s) != len(t):
        #     return False

        # countDict = {}

        # for i in range(len(s)):
        #     countDict[s[i]] = countDict.get(s[i],0)+1
        #     countDict[t[i]] = countDict.get(t[i],0)-1

        # for key in countDict:
        #     if countDict[key] != 0:
        #         return False      
        # return True









        # # sDict = {}
        # # tDict= {}

        # # for char in s:
        # #     if char in sDict:
        # #         sDict[char] += 1
        # #     else:
        # #         sDict[char] = 1
        # # for char in t:
        # #     if char in tDict:
        # #         tDict[char] += 1
        # #     else:
        # #         tDict[char] = 1
            
        # # if (len(sDict) != len(tDict)):
        # #     return False

        # # for k in sDict:
        # #     if sDict.get(k,0) != tDict.get(k,0):
        # #         return False
        # # return True
