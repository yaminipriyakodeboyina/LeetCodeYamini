class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        '''
        oerder start

        order end
        greedily accept tasks that ends early

        sort by end

        [1,3], [1,4]

        [1,2], [2,3], [3,4], [1,3]

        [1,2], [1,3], [2,3]

        '''

        intervals.sort(key = lambda x:x[1])

        lastend = float("-inf")
        result = 0
        for interval in intervals:

            if interval[0] >= lastend:
                lastend = interval[1]
            else:
                result +=1
        return result




























        # #greedy
        # intervals.sort(key=lambda x:x[1])
        # end = float("-inf")
        # count = 0
        # for x,y in intervals:
        #     if end <= x:
        #         end = y
        #     else:
        #         count+=1
        # return count

            

        