class Solution:
    def firstUniqChar(self, s: str) -> int:
        d = {}
        for c in s:
            d[c] = d.get(c,0) + 1
        print(d)
        for i, k in enumerate(d):
            if d[k] == 1:
                return s.find(k)
        return -1
        