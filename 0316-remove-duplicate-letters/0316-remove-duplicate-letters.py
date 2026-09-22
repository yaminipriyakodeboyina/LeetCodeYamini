class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        
        '''
        abbac

        bcab

        bcab
        bca

        bcacab
        acb

        acb
        '''

        stack = []
        last = {}
        for i, char in enumerate(s):
            last[char] = i
        
        seen = set()
        for i,char in enumerate(s):
            if char not in seen:
                while stack and stack[-1] > char and i < last[stack[-1]]:
                    seen.remove(stack[-1])
                    stack.pop()
                    
                stack.append(char)
                seen.add(char)
        return "".join(stack)

