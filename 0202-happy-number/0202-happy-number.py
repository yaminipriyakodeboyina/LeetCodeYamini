class Solution:
    def isHappy(self, n: int) -> bool:
        def cal(n):
            sum = 0
            while n != 0:
                d = n%10
                sum += d**2
                n = n//10
            return sum
        
        seen = set()
        count =0
        while n != 1 and n not in seen:
            seen.add(n)
            n= cal(n)
            count +=1
        return True if n==1 else False


        