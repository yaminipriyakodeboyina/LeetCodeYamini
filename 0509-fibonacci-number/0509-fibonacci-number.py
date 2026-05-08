class Solution:
    def fib(self, n: int) -> int:

        '''
        if n == 0:
            return 0
        if n==1:
            return 1
        f1 = 0
        f2 = 1

        for i in range(2,n+1):
            f3 = f2+f1
            f1=f2
            f2 = f3
        rwtuen f2
        '''

        if n == 0:
            return 0
        if n == 1:
            return 1
        
        f1 = 0
        f2 = 1

        for i in range(2,n+1):
            f3 = f2 + f1
            f1 = f2
            f2 = f3
        return f2
        