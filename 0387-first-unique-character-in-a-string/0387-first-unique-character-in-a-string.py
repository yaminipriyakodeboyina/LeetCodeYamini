import collections
class Solution:
    def firstUniqChar(self, s: str) -> int:

        '''
        1.map  counter for chars
        2. iterate through every element in the map and 
        3.return the 1st element that has count 1
        '''
        # charDict = Counter(s)
        # print(charDict)
        # for i,char in enumerate(s):
        #     if charDict[char] == 1:
        #         return i
        # return -1


        charDict = Counter(s)
        for i,char in enumerate(s):
            if charDict[char] == 1:
                return i
        return -1





        # d = {}
        # for c in s:
        #     d[c] = d.get(c,0) + 1
        # print(d)
        # for i in range(len(s)):
        #     if d[s[i]] == 1:
        #         return i
        # return -1
        