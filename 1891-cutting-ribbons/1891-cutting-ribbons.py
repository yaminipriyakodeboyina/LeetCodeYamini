class Solution:
    def maxLength(self, ribbons: List[int], k: int) -> int:


        '''
        min = 1
        max = min(ribbons)



        def get_max_ribbon_size

            binary

            if canCut(mid):
                left = mid
            else:
                right = mid - 1

        def canCut()x:
            cuts = 0
            for i in range(n):
                cuts = (ribbon[i]//x)-1
                if cuts >=k:
                    retrun tUE
            return False

        nmlog(n)



        '''
        def canCut(x):
            if x ==0:
                return 0
            cuts = 0
            
            for i in range(n):
                cuts += (ribbons[i]//x)
                if cuts >=k:
                    return True
            return False


        left = 0
        right = max(ribbons)
        n = len(ribbons)
        while left < right:
            mid = ((left+right)//2)+1

            if canCut(mid):
                left = mid
            else:
                right = mid - 1
        return right
       
       
        # Brute
        # O(logn) Binary Search
        # left  = 0 , right = max(ribbons)
        # cuts with mid < target
        #left = mid +1
        # cuts with mid > target
        # right = mid -1
        # # left
        # def getRibbons(mid):
        #     if mid ==0:
        #         return 0
        #     c = 0
        #     for r in ribbons:
        #         c += r//mid
        #     return c
        # left = 0
        # right = max(ribbons)

        # while left < right:
        #     mid = (left+right)//2 + 1
        #     midRibbons = getRibbons(mid)
        #     if midRibbons < k:
        #         right = mid -1
        #     elif midRibbons >= k:
        #         left = mid
        # return right
                
        