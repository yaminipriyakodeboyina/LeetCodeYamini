class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:

        '''
        [a,b][c,d]
        '''
        pairs.sort(key = lambda x:x[1])
        end = float("-inf")
        count = 0
        for x,y in pairs:
            if end < x:
                end = y
                count+=1
            
        return count
        