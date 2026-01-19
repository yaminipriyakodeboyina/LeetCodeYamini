class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def getWord(s):
            stack = []
            for char in s:
                if char == '#':
                    if stack:
                        stack.pop()
                else:
                    stack.append(char)
            return "".join(stack)
        return getWord(s) == getWord(t)
