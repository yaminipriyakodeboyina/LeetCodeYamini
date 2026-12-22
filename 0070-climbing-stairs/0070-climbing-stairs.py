class Solution:
    def climbStairs(self, n: int) -> int:


        '''

        n


        1 2 (2)+1

        tn  = tn-1+tn-2
        '''


        if n == 1:
            return 1

        a = 1
        b = 2

        for i in range(3, n+1):
            c= a+b
            a = b
            b = c

        return b
        