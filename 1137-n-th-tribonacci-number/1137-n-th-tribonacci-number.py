class Solution:
    def tribonacci(self, n: int) -> int:
        result = [0] * (n+1)

        for i in range(n+1):
            if i == 0:
                result[i] = 0
            elif i == 1 or i == 2:
                result[i] = 1
            else:
                result[i] = result[i-3]+result[i-2]+ result[i-1]
        return result[n]
            

        