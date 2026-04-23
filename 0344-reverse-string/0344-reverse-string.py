class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """

        '''
        two pointer 
        p1 = 0
        p2 = len(s)-1

        while p1 < p2:
            s[p1],s[p2] = s[p2], s[p1]
        return s
        '''

        p1 = 0 # 0
        p2 = len(s)-1 # 4

        while p1 < p2: # 2 < 2
            s[p1], s[p2] = s[p2], s[p1] # o, l, l ,e, h
            p1 += 1
            p2 -= 1
        
        return s
        