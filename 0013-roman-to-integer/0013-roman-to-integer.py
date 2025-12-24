class Solution:
    def romanToInt(self, s: str) -> int:
        roman = {"I":1, "V":5,"X":10, "L":50, "C":100, "D":500, "M":1000}
        ans = 0
        prev = None
        for i in range(len(s)-1, -1, -1):
            num = roman[s[i]]
            if prev != None and prev > num:
                num = num * -1
            ans = ans + num
            prev = num
        return ans
            

            
        
        