class Solution:
    def isHappy(self, n: int) -> bool:
        # take the number cal squares of digit and add
        # check if 1 return Ture
        # check it is hash set if yes false else add

        def cal_happy_number(num): #100
            sum_digits =0 #0
            while num != 0: # 1
                sum_digits += (num%10)**2 # 0+1
                num = num//10 # 0
            return sum_digits # 1

        slow = fast = n

        while True: 
            slow = cal_happy_number(slow) # 100
            fast = cal_happy_number(cal_happy_number(fast)) # 1
            if slow ==1 or fast ==1:
                return True
            elif slow == fast:
                return False
                


        # seq = set()

        # while True:
        #     num = n 
            
        #     if sum_digits ==   1:
        #         return True
        #     elif sum_digits in seq:
        #         return False
        #     else:
        #         seq.add(sum_digits)
        #     n = sum_digits

       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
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


        