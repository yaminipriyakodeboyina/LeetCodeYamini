class Solution:
    def isValid(self, s: str) -> bool:
        d = {"}":"{", "]":"[", ")":"("}
        stack = []
        for char in s:
            if char in "({[":
                stack.append(char)
            elif char in "}])":
                if not stack or stack[-1] != d[char]:
                    return False
                last = stack.pop()
        return True if not stack else False
                    
        