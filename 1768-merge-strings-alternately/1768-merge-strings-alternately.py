class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l1 = len(word1)
        l2 = len(word2)
        result = []
        word1First = True
        if l1 > l2:
            word1, word2 = word2, word1
            word1First = False
        
        for i in range(len(word1)):
            if word1First:
                result.append(word1[i])
                result.append(word2[i])
            else:
                result.append(word2[i])
                result.append(word1[i])
        result.append(word2[i+1:])
        return "".join(result)

