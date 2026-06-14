class Solution:
    def checkValidString(self, s: str) -> bool:
        '''
        two stacks
        ( push
        ) pop
        * push in another stack
        index in stack

        '''
        open_brackets = []
        asterisks = []
        for i in range(len(s)):
            if s[i] == "(":
                open_brackets.append(i)
            elif s[i] == "*":
                asterisks.append(i)
            elif s[i] == ")":
                if open_brackets:
                    open_brackets.pop()
                elif asterisks:
                    asterisks.pop()
                else:
                    return False
                
        
        while open_brackets:
            if not asterisks:
                return False
            if open_brackets.pop() > asterisks.pop():
                return False
        
        return True