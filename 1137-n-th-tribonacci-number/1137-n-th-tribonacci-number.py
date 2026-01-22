class Solution:
    def tribonacci(self, n: int) -> int:
        t2, t1, t0 = 1,1,0
        if n==0:
            return t0;
        elif n==1 or n==2:
            return 1
        for i in range(3,n+1):
            tn = t2+t1+t0
            t0 = t1
            t1 = t2
            t2 = tn
        return tn

        