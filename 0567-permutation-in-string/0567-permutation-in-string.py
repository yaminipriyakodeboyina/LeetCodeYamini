class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        '''
        s1 and s2

        s2 has permutation of s1
        True/false

        s1 code

        iterate over the s2:
            create the code
            if j-i+1 = len(s1)
                euqte it teh s1 code:
                    thrn return True

                decrese
                decrement in window code

        Time complexity : O(n*m+m)
        Space complexity: O(m+n)
        '''

        n1 = len(s1)
        n2 = len(s2)
        s1_code = [0]*26
        window = [0] *26
        left = 0

        for i in range(n1):
            s1_code[ord(s1[i]) - ord("a")] += 1


        for i in range(n2):
            window[ord(s2[i]) - ord("a")] += 1
            
            if i-left+1 == n1:
                if window == s1_code:
                    return True
                
                window[ord(s2[left]) - ord("a")] -= 1
                left += 1
        return False
            






































        # '''
        # s2_code
        # build s1_code
        # iterate over s1
        #     add to d1_code
        #     i>= length of s2
        #         s1_code == s2_code:
        #         retrun True
        #     i-len(s1_code) make it 0
        # return False
        # '''
        