class Solution:
    def longestValidParentheses(self, s: str) -> int:
        '''
        ((())]]]
        
        add to the satck if openparamnthesis
        if closed parathesis and pop if stack[-1] corresponding open paranthesis and note the length
        invalid cases empty stack

        ()()
        ((()))

        ()()

        (()()(
        (()))()

        (()(())(

        (())
)
        -1
        '''

        stack = []
        stack.append(-1)
        max_so_far = 0
        curr = 0
        for i,char in enumerate(s):
            if char == "(":
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    max_so_far = max(max_so_far, i-stack[-1])
                
        return max_so_far


        