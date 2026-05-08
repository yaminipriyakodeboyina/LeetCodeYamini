class Solution:
    def trailingZeroes(self, n: int) -> int:

        '''
        n/5+ x/5+y/5. 0
        '''

        result = 0

        while n!=0: # 5/5
            n= n//5
            result += n
        return result
        