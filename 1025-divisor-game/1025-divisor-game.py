class Solution:
    def divisorGame(self, n: int) -> bool:

        '''
        n = 8
        x = 2
        8-2 = 6
        6 -> 8

        x=3
        6-3 = 3
        3 -> 6

        x= 1

        squence even or odd
        x = 1
        count = 0
        while x < n:
            if n%x ==0:
                n = n-x
            count += 1
        return True if count % 2 == 0 or False
        


        '''

        x = 1
        count = 0
        while x < n: # 2

            if n%x ==0:
                n = n-x
            count += 1
        return False if count % 2 == 0 else True
        