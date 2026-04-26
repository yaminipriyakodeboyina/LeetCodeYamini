class Solution:
    def removeDuplicates(self, s: str) -> str:

        '''
        stack

        iterate through the array
        if stack not empty and stack[-1] == num:
            stack.pop()
            i+=1
            stack.append
            i+=1

        '''

        stack = []

        for char in s:
            if stack and stack[-1] == char:
                stack.pop()
            else:
                stack.append(char)
        return "".join(stack)


        # stack = [] 
        # for char in s:
        #     if stack and stack[-1] == char:
        #         stack.pop()
        #     else:
        #         stack.append(char)
        # return "".join(stack)
         
        