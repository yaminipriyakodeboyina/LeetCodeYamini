class Solution:
    def removeKdigits(self, num: str, k: int) -> str:


        '''
        num 
        k


        425
        
        45
        num !=0
            num % 10
            num/10
        put them into list
        sort them
        remove first


        25

        1432219
        1
        
        19

        13245



        '''

        queue = []

        for digit in num:

            while k >0 and queue and queue[-1] > digit:
                queue.pop()
                k -=1
            queue.append(digit)

        while k > 0:
            queue.pop()
            k-=1
        result = "".join(queue).lstrip("0")

        return result if result != "" else "0"


                
        