
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        
        
        wordSet = set(wordDict)

        def findSentences(i):
            if i >= n:
                return [""]
            if i in memo:
                return memo[i]
            ans = []

            for j in range(i+1, len(s)+1):
                word = s[i:j]

                if word in wordDict:
                    sentences = findSentences(j)

                    for sentence in sentences:
                        if sentence == "":
                            ans.append(word)
                        else:
                            ans.append(word + " " + sentence)
            memo[i] = ans
            return ans
            
        memo = {}
        n = len(s) 
        return findSentences(0)

