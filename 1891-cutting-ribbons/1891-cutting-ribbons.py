class Solution:
    def maxLength(self, ribbons: List[int], k: int) -> int:
        # Brute
        # O(logn) Binary Search
        # left  = 0 , right = max(ribbons)
        # cuts with mid < target
        #left = mid +1
        # cuts with mid > target
        # right = mid -1
        # left
        def getRibbons(mid):
            if mid ==0:
                return 0
            c = 0
            for r in ribbons:
                c += r//mid
            return c
        left = 0
        right = max(ribbons)

        while left < right:
            mid = (left+right)//2 + 1
            midRibbons = getRibbons(mid)
            if midRibbons < k:
                right = mid -1
            elif midRibbons > k:
                left = mid +1
            else:
                left = mid
        return right
                
        