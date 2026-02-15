class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        def getInterleavingString(i,j,k):
            if k >= len(s3) and i >= len(s1) and j >= len(s2):
                return True
            if k >= len(s3):
                return False
            result = False
            if i < len(s1) and s1[i] == s3[k]:
                result = getInterleavingString(i+1,j,k+1)
            if result:
                return True
            if j < len(s2) and s2[j] == s3[k]:
                result = getInterleavingString(i,j+1,k+1)
            return result
        if len(s3) != len(s1) + len(s2):
            return False
        return getInterleavingString(0,0,0)


        