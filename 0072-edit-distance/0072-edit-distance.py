from functools import cache
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:




        '''
        word1 -> word2

        insert delete replace

        dp(i,j). 



        '''

        @cache
        def dp(i,j):

            if i == m:
                return n - j

            if j == n:
                return m-i

            if word1[i] == word2[j]:
                return dp(i+1,j+1)

            insert = 1+dp(i,j+1)
            delete = 1+dp(i+1,j)
            edit = 1+dp(i+1,j+1)

            return min(insert,delete, edit)

        



        m = len(word1)
        n = len(word2)
        return dp(0,0)


        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        



#         '''
#         word1 to word2

#         insert, delete and replace

#         3 choices to make i in word

#         3^n time complexity

#         dp(i,j).  word1[i:] to word2[j]

#         def dp(i,j)

#         base case:
#             if j == len(word2):
#                 retunr len(word1)-j
            
#             if i == len(word1):
#                 return j-len(word2)


#         transition result = float("inf")
#         insert = 1+dp(i,j+1)
#         delete = 1+dp(i+1,j)
#         replace = 1+dp(i+1,j+1)

#         result = min(insert, delete, replace)

#         return result

#         3^n
        

#         TC O(n^2)
#         SC O(n^2)

#         "as"
#         "a"

#         "ant"
#         "any"

#         '''
#         @cache
#         def dp(i, j):

#             if j == len(word2):
#                 return len(word1) - i
            
#             if i == len(word1):
#                 return len(word2) - j

#             if word1[i] == word2[j]:
#                 return dp(i+1,j+1)
#             result = float("inf")
            
#             insert = 1 + dp(i, j+1)
#             delete = 1 + dp(i+1, j)
#             replace = 1 + dp(i+1, j+1)

#             result = min(insert, delete, replace)

#             return result 


#         return dp(0,0)

#         '''
#             c   b   c
#         c   0   0   0
#         d   0   0
#         e
#         '''











# #         '''

# #         cat
# #         rat

# #         caasdt
# #         casdte. 2- operation.  a-delete e- insert
# #         n unmactched char. 3^n

# #         casd -3

# #         casd - 1 storimng memo

# #             a
# #        (1) delete  (1)insert     (1)replace 
# #         0           2           2           index-2

# #         insert, delete, replace - 
# #         bactracking
# #         text1i === text2j
# #             i+1,j+1
# #         insert, delete, replace take min and store inmemo
# #         return

# #         @cahe
# #         def bactracking(i,j)
# #             if i = len(tex1:
# #                 return len(text2)-j
# #             if (i,j) in memo:
# #                 return memo[(i,j)]

# #             if text1[i] == text2[j]:
# #                 memo[(i,j)] = bactracking(i+1,j+1)
                
# #             else:
# #                 insert = bactracking(i,j+1)

# #                 delete = bactracking(i+1,j)
# #                 replace = bactracking(i+1,j+1)

# #                 memo[(i,j)] = 1+min(insert, delete, replace)

# #             return memo[(i,j)]


# #                     i       j       text1[i]      text2[j]       memo        return
# #                     0       0           a           a                           bactracking(1,1) return 1
# #                     1       1           b           c                           insert  -   acbc  1+bactracking(1,2) # 2
# #                                                                                 delete  -   ac  1+backtracking(2,1) return 1
# #                                                                                 replace -   acc 1+bactracking(2,2) 3
# # bactracking(2,1)    2       1           c           c                           bactracking(3,2) return 0
# #  bactracking(2,1)   2       2           b           c                           insert 1+bactrcking(2,2) return 2   

# #  bactrcking(2,2)    2       2           b                                       return 1 
# #         abc
# #         ac

# #         '''







# #         # '''
# #         # @cache
# #         # base
# #         # if i > len(word1)
# #         #     return len(word2)-j
# #         # j> len(word2):
# #         #     return len(word1)-i
# #         # insert i, j+1
# #         # delete i+1, j
# #         # replace i+1, j+1
# #         # return 1+min

# #         # return backtracking(0,0)
# #         # 0 1 2 3 4 5

# #         # '''
# #         # @cache
# #         # def getMinDistance(i,j):
# #         #     if i == len(word1):
# #         #         return len(word2)-j
                
# #         #     if j == len(word2):
# #         #         return len(word1)-i

# #         #     if word1[i] == word2[j]:
# #         #         return getMinDistance(i+1,j+1)

# #         #     insert = getMinDistance(i, j+1)
# #         #     delete = getMinDistance(i+1, j)
# #         #     replace = getMinDistance(i+1, j+1)
# #         #     return 1 + min(insert, delete, replace)
# #         # return getMinDistance(0,0)

# #         # # TC O(nm) SC O(mn)






























# #         # # @cache
# #         # # def dfs(word1Index, word2Index):
# #         # #     if word1Index == len(word1):
# #         # #         return len(word2) - word2Index

# #         # #     if word2Index == len(word2):
# #         # #         return len(word1) - word1Index
            
# #         # #     if word1[word1Index] == word2[word2Index]:
# #         # #         return dfs(word1Index+1, word2Index+1)
            
# #         # #     insert = dfs(word1Index, word2Index+1)
# #         # #     delete = dfs(word1Index+1, word2Index)
# #         # #     replace = dfs(word1Index+1, word2Index+1)

# #         # #     return 1+ min(insert, delete, replace)
# #         # # return dfs(0,0)

# #         @cache
# #         def backtracking(i, j):
# #             if len(text1) == i:
# #                 return len(text2)-j

# #             if len(text2) == j:
# #                 return len(text1)-i

# #             result = None
# #             if text1[i] == text2[j]:
# #                 result = backtracking(i+1,j+1)

# #             else:
# #                 insert = backtracking(i,j+1)
# #                 delete = backtracking(i+1,j)
# #                 replace = backtracking(i+1, j+1)
# #                 result = min(insert, delete, replace)+1

# #             return result
# #         text1 = word1
# #         text2 = word2
# #         return backtracking(0,0)

            