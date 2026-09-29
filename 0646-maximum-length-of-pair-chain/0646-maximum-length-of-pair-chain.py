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
        end = float("-inf")
        count = 0
        for i, pair in enumerate(pairs):
            if end < pair[0]:
                count+=1
                end = pair[1]


        return count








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