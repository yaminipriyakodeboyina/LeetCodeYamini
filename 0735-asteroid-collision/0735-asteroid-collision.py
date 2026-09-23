class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:

        '''
        -4,2,-3,6,-5

        + right. and - left

        4

        O(n^2)

        -4 2

        <-  ->   

        <-  <-

        -> <-

        

        '''
        stack = []

        for ast in asteroids:
            flag = True
            while stack and stack[-1] > 0 and ast < 0:

                if abs(stack[-1]) < abs(ast):
                    stack.pop()
                    continue
                elif abs(stack[-1]) == abs(ast):
                    stack.pop()
    
                flag = False
                break;
            if flag:
                stack.append(ast)

        return stack









        