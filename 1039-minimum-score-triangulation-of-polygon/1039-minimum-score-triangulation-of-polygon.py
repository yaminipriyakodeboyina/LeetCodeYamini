class Solution:
    def minScoreTriangulation(self, values: List[int]) -> int:
        '''
        0,1,2...n-1,0,1
        2,....n-1,1,0

        0,1,2. 2,3,4


        '''

        @cache
        def getScore(left, right):
            if right-left < 2:
                return 0
            min_val = float("inf")
            for k in range(left+1, right):
                total = getScore(left,k)
                total+= (values[left]*values[k]*values[right])
                total += getScore(k, right)
                min_val = min(min_val, total)

            return min_val

        return getScore(0, len(values)-1)
