class Solution:
    def isPalindrome(self, s: str) -> bool:

        '''
        l = 0
        r = len(s) -1
        while l< r:
            if not s[l].alphanum():
                l += 1
                continue
            elif not s[r].alphanum():
                r -= 1
                contnie
            else:
                if s[l] != s[r]:
                    return False
                    
                l+=1
                r-=1
                

        '''
        s = s.lower()
        l = 0
        r = len(s) -1
        while l< r:
            if not s[l].isalnum():
                l += 1
                continue
            elif not s[r].isalnum():
                r -= 1
                continue
            else:
                if s[l] != s[r]:
                    return False 
                l+=1
                r-=1

        return True



# think about ways to optimize while writing code
# check whether you are incorperating all contstraints













        # f = 0
        # l = len(s) - 1

        # while f < l:
        #     if not s[f].isalnum():
        #         f += 1
        #         continue
        #     if not s[l].isalnum():
        #         l -= 1
        #         continue
        #     if s[f].lower() != s[l].lower():
        #         return False
        #     f += 1
        #     l -= 1
        # return True
            