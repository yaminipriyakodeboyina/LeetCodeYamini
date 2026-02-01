class Solution:
    def residuePrefixes(self, s: str) -> int:
        prefixSet = set()
        count = 0
        for i in range(len(s)):
            prefixSet.add(s[i])
            if len(prefixSet) == (i+1) % 3:
                count +=1
        return count


        