class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        '''
        @cache
        base
        if i > len(word1)
            return len(word2)-j
        j> len(word2):
            return len(word1)-i
        insert i, j+1
        delete i+1, j
        replace i+1, j+1
        return 1+min

        return backtracking(0,0)
        0 1 2 3 4 5

        '''
        @cache
        def getMinDistance(i,j):
            if i == len(word1):
                return len(word2)-j
                
            if j == len(word2):
                return len(word1)-i

            if word1[i] == word2[j]:
                return getMinDistance(i+1,j+1)

            insert = getMinDistance(i, j+1)
            delete = getMinDistance(i+1, j)
            replace = getMinDistance(i+1, j+1)
            return 1 + min(insert, delete, replace)
        return getMinDistance(0,0)

        # TC O(nm) SC O(mn)






























        # @cache
        # def dfs(word1Index, word2Index):
        #     if word1Index == len(word1):
        #         return len(word2) - word2Index

        #     if word2Index == len(word2):
        #         return len(word1) - word1Index
            
        #     if word1[word1Index] == word2[word2Index]:
        #         return dfs(word1Index+1, word2Index+1)
            
        #     insert = dfs(word1Index, word2Index+1)
        #     delete = dfs(word1Index+1, word2Index)
        #     replace = dfs(word1Index+1, word2Index+1)

        #     return 1+ min(insert, delete, replace)
        # return dfs(0,0)