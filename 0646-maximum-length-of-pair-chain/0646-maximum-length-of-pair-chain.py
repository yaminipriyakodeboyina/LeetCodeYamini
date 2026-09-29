class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:


        '''
        [a,b] [c,d]
        b < c

        we can sort with start time if intervals

        end

        iterate over the pairs:

            if not result:
                add to result
            else:
                end > start
                    discard
                else:
                    add to the result

        '''

        pairs.sort(key = lambda x:x[1])
        result = []
        
        for i, pair in enumerate(pairs):
            if not result:
                result.append(pair)
            else:
                if result[-1][1] < pair[0]:
                    result.append(pair)
        return len(result)








        # # '''
        # # [a,b][c,d]
        # # '''
        # # pairs.sort(key = lambda x:x[1])
        # # end = float("-inf")
        # # count = 0
        # # for x,y in pairs:
        # #     if end < x:
        # #         end = y
        # #         count+=1
            
        # # return count
        


        # pairs.sort(key = lambda x:x[1])
        # # pairs.sort(key = lambda x:x[0])
        # last_end = float("-inf")
        # chain = 0
        # for pair in pairs:
        #     if last_end < pair[0]:
        #         chain+=1
        #         last_end = pair[1]
        # return chain