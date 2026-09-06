class Solution:
    def isValid(self, s: str) -> bool:

        '''
        ({[]})
        
        (} return Fale
        ({}) stack - True
        ({} - return False

        itearte over the s:
            if open bracket
                add to the stack
            else:
                stack top != corresponding open bracket
                    return False
        return True stack is empty or False if not empty

        '''

        bracket = {")":"(", "}":"{", "]":"["}
        stack = []
        for char in s:
            if char in "{[(":
                stack.append(char)
            else:
                if not stack or stack.pop() != bracket[char]:
                    return False
        return True if not stack else False


        
