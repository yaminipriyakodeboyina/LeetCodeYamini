
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        
        '''
        dp
        ans = []
        path
        def getSentence(i):
            if i >= len(s):
                ans.append(" ".join(path))

            for j in range(i+1,len(s)):
                if s[i:j] in wordDict:
                    path.append(s[i:j])
                    getSentence(j)
                    path.pop()
                


        '''

        # def getSentence(i):
        #     if i >= len(s):
        #         ans.append(" ".join(path))
                

        #     for j in range(i+1,len(s)+1):
        #         if s[i:j] in wordDict:
        #             path.append(s[i:j])
        #             getSentence(j)
        #             path.pop()

        # ans = []
        # path = []
        # getSentence(0)
        # return ans


        wordSet = set(wordDict)

        def findSentence(i):

            if i >= n:
                return [""]

            if i in memo:
                return memo[i]
            ans = []
            for j in range(i+1,len(s)+1):
                word = s[i:j]

                if word in wordSet:
                    sentences = findSentence(j)

                    for sentence in sentences:
                        if sentence == "":
                            ans.append(word)
                        else:
                            ans.append(word + " " + sentence)
            memo[i] = ans
            return ans



        n = len(s)
        memo = {}
        return findSentence(0)
        
        