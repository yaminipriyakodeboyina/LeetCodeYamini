class Solution:
    def isHappy(self, n: int) -> bool:
        # take the number cal squares of digit and add
        # check if 1 return Ture
        # check it is hash set if yes false else add

        seq = set()

        while True:
            num = n 
            sum_digits =0
            while num != 0:
                sum_digits += (num%10)**2
                num = num//10
            if sum_digits ==   1:
                return True
            elif sum_digits in seq:
                return False
            else:
                seq.add(sum_digits)
            n = sum_digits

       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
        # def cal(n):
        #     sum = 0
        #     while n != 0:
        #         d = n%10
        #         sum += d**2
        #         n = n//10
        #     return sum
        
        # seen = set()
        # count =0
        # while n != 1 and n not in seen:
        #     seen.add(n)
        #     n= cal(n)
        #     count +=1
        # return True if n==1 else False


        