class Solution:
    def isPalindrome(self, s: str) -> bool:

        
        '''
        left = 0
        right = len(s)

        while left < right:
            if s[right is not alnum
                right -= 1
            elif left not alnum
                left +=1
            l!=right
            returnn False
        return True
        tc O(n)
        sc O(1)
        '''

        left = 0
        right = len(s)-1

        while left <= right:
            if not s[right].isalnum():
                right -= 1
            elif not s[left].isalnum():
                left += 1
            elif s[left].lower() != s[right].lower():
                return False
            elif s[left].lower() == s[right].lower():
                left += 1
                right -= 1
        return True
















#         '''
#         l = 0
#         r = len(s) -1
#         while l< r:
#             if not s[l].alphanum():
#                 l += 1
#                 continue
#             elif not s[r].alphanum():
#                 r -= 1
#                 contnie
#             else:
#                 if s[l] != s[r]:
#                     return False
                    
#                 l+=1
#                 r-=1
                

#         '''
#         s = s.lower()
#         l = 0
#         r = len(s) -1
#         while l< r:
#             while l < r and not s[l].isalnum():
#                 l += 1
#             while l < r and not s[r].isalnum():
#                 r -= 1
      
#             if s[l] != s[r]:
#                 return False 
#             l+=1
#             r-=1

#         return True



# # think about ways to optimize while writing code
# # check whether you are incorperating all contstraints













#         # f = 0
#         # l = len(s) - 1

#         # while f < l:
#         #     if not s[f].isalnum():
#         #         f += 1
#         #         continue
#         #     if not s[l].isalnum():
#         #         l -= 1
#         #         continue
#         #     if s[f].lower() != s[l].lower():
#         #         return False
#         #     f += 1
#         #     l -= 1
#         # return True
            