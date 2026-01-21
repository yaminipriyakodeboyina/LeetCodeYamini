class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        # stack = []
        # pre = []
        # for char in s:
        #     if stack and char == ')':
        #         stack.pop()
        #         if stack:
        #             pre.append(')')
        #     elif not stack and char == '(':
        #         stack.append('(')
        #     elif stack and char == '(':
        #         pre.append('(')
        #         stack.append('(')
        # return "".join(pre)

        stack = []
        pre = []
        for char in s:
            if stack and char == ')':
                stack.pop()
                if stack:
                    pre.append(')')
            elif char == '(':
                if stack:
                    pre.append('(')   
                stack.append('(')
        return "".join(pre)

