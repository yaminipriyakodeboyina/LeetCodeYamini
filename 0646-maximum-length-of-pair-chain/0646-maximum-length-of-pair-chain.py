class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:

        # '''
        # [a,b][c,d]
        # '''
        # pairs.sort(key = lambda x:x[1])
        # end = float("-inf")
        # count = 0
        # for x,y in pairs:
        #     if end < x:
        #         end = y
        #         count+=1
            
        # return count
        


        pairs.sort(key = lambda x:x[1])
        # pairs.sort(key = lambda x:x[0])
        last_end = float("-inf")
        chain = 0
        for pair in pairs:
            if last_end < pair[0]:
                chain+=1
                last_end = pair[1]
        return chain