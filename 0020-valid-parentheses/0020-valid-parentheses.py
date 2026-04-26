class Solution:
    def isValid(self, s: str) -> bool:

        ''''
        stack and push if it is open bracket
        if it is closed bracket, pop and see if it matching open bracket
        if yes retirn true
        else return false
        '''

        stack = [] # "([])"
        parentheses = {"}":"{", ")":"(","]":"["} # 

        for char in s:
            if char in "{([":
                stack.append(char) # ([)
            elif not stack or stack.pop() != parentheses[char]: # []
                    return False
        return not stack

















        # d = {"}":"{", "]":"[", ")":"("}
        # stack = []
        # for char in s:
        #     if char in "({[":
        #         stack.append(char)
        #     elif char in "}])":
        #         if not stack or stack[-1] != d[char]:
        #             return False
        #         last = stack.pop()
        # return not stack
                    
        