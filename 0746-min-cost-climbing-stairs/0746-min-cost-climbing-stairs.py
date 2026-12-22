class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:


        '''

        array cost

        0, or 1


        0.          1               2                   n
        
        cost[0].     cost[1]        min(0th, 1st)       min(tn-1, tn-2)


        '''
        n = len(cost)
        if n == 0:
            return 0
        elif n == 1:
            return cost[0]

        a = 0

        b = 0

        for i in range(2, n+1):
            c = min(a+cost[i-2], b+cost[i-1])

            a = b
            b = c

        return b






        