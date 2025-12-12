class Solution:
    def climbStairs(self, n: int) -> int:
#     dp
#       dp(i) = dp(i-1) + dp(i-2)
        def dp(i):
            if i==0:
                return 1
            if i==1:
                return 2
            if i in mem:
                return mem[i]
            mem[i] = dp(i-1) + dp(i-2)
            return mem[i]
        mem = {}
        return dp(n-1)