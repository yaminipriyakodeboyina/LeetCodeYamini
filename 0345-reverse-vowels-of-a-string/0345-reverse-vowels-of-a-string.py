class Solution:
    def reverseVowels(self, s: str) -> str:
        v = "aeiou"
        ls = list(s)
        f = 0
        l= len(s) -1
        
        while f<l:
            if ls[f].lower() in v and ls[l].lower() in v:
                ls[f], ls[l] = ls[l], ls[f]
                f += 1
                l -= 1
                continue
            if ls[f].lower() not in v:
                f += 1
            if ls[l].lower() not in v:
                l -=1
        return "".join(ls)
            