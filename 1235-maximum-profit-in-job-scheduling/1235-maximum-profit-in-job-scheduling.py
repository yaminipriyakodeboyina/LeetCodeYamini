class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:


        '''

        0 2 
        3 4
        10 4

        (0,3,10) (2,4,5) (5,7,10)

        first (start, end, profit) sort them
        dp(i) give the max_profit you get from jobs[i:]

        skip dp(i+1)

        or 
        next_job - biset(starts, end, l0 = i+1)
        take it currnt_profit + dp(nextjob)

        take max

        return max



        dp(0)

        TC O(nlogn)
        SC O(n)
        '''


        jobs = sorted(zip(startTime, endTime, profit))

        starts = [start for start,_,_ in jobs]


        def find_next(target, lo):
            left = lo
            right = len(starts)

            while left < right:

                mid = (left+right)//2
                if starts[mid] >= target:
                    right = mid
                else:
                    left = mid+1
            return left




        @cache
        def dp(i):

            if i == len(jobs):
                return 0
            start, end, profit = jobs[i]
            # skip
            skip = dp(i+1)

            # take
            next_job = find_next(end, i+1)

            take = profit+dp(next_job)

            return max(skip, take)

        return dp(0)
        


