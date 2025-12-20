class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        def addRest(start, word):
            for i in range(start, len(word)):
                ans.append(word[i])
        ans = []
        p1, p2 = 0,0
        l1 , l2 = len(word1), len(word2)

        while p1 < l1 and p2 < l2:
            ans.append(word1[p1])
            ans.append(word2[p2])
            p1 +=1
            p2 +=1
        
        if l1 > l2:
            addRest(p1, word1)
        elif l2 > l1:
            addRest(p2, word2)
        return "".join(ans)

s = Solution()
print(s.mergeAlternately("ab", "pq"))






        


        

        