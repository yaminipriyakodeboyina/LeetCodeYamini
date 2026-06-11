class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        @cache
        def dfs(word1Index, word2Index):
            if word1Index == len(word1):
                return len(word2) - word2Index

            if word2Index == len(word2):
                return len(word1) - word1Index
            
            if word1[word1Index] == word2[word2Index]:
                return dfs(word1Index+1, word2Index+1)
            
            insert = dfs(word1Index, word2Index+1)
            delete = dfs(word1Index+1, word2Index)
            replace = dfs(word1Index+1, word2Index+1)

            return 1+ min(insert, delete, replace)
        return dfs(0,0)