class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        gotWord = False
        c = 0
        for i in (range(len(s)-1, -1,-1)):
            if gotWord and s[i] == " ":
                break
            elif s[i] != " ":
                gotWord = True
                c+=1
                
        return c

        