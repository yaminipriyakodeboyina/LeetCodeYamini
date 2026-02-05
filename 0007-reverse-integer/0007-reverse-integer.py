class Solution:
    def reverse(self, x: int) -> int:  
        result = 0
        sign = 1
        digit = 0
        if x < 0:
            sign = -1
            x = x * -1
        while x!= 0:
            digit = x%10
            x = x//10
            result = result*10 + (digit)
            print(digit)
        if sign == 1 and result > 2**31 - 1:
            return 0
        if sign == -1 and ((result*-1) < -2**31):
            return 0
        return result*sign
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # if x>0:
        #     k=str(x)
        #     k=int(k[::-1])
        # else:
        #     k=str(-x)
        #     k=int(k[::-1])
        
        # if  k< 2**31-1:
        #     if x<0:
        #         k=-k
        # else:
        #     return 0        
        # return k