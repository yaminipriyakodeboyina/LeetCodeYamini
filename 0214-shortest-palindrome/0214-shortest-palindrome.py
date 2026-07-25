class Solution:
    def shortestPalindrome(self, s: str) -> str:
        
        '''

        ab

        ba
        ab

        ab
        ba
        l = len()


        aa
        baab
        cabac

        iterate end over the len(s)
            iterate start from 0 to end+1
                if end-start <=2 or s[start+1]][end-1]
                        s[start][end] = True
                else:   
                    if start == 1:
                        return s[end::-1]+s
        # retyurn s
        # '''
        # n = len(s)
        # is_pal = [[False]*n for _ in range(n)]
        
        # # print(is_pal)
        # for end in range(n):
        #     for start in range(end+1):
        #         if s[start] == s[end]:
        #             if end-start <=2 or is_pal[start+1][end-1]:
        #                 is_pal[start][end] = True
        # # print(is_pal[0][6])
        # for end in range(n-1,-1,-1):
        #     if is_pal[0][end]:
        #         return s[end+1:][::-1]+s
        # return s
        '''
        abad

        daba
        '''
        


        rev = s[::-1]
        n = len(s)
        for k in range(n):
            if s[:n-k] == rev[k:]:
                return rev[:k]+s

        return ""
        