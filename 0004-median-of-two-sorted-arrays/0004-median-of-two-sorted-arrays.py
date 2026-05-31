class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        '''
        m
        n

        binarysearch

        m+n

        partitionA - left nums1
        partitionB - right nums2
        partionA+partionB = (m+n+1)//2

        nums1
        mid = m//2

        nums2
        mid  = total - (m//2)

        nums1[partionA-1] > nums2[partionB]. right = mid-1
        nums2[partionB-1] > nums1[partipnA]  left = mid+1

        median total is odd max(nums1[partionA-1], nums2[partionB-1])
        even mean of max(nums1[partionA-1], nums2[partionB-1]) min(nums1[partionA], nums2[partionB]) min()
        '''
        # [1,3] [2]
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m = len(nums1) # 4
        n =  len(nums2) # 5

        total = m+n # 3
        left = 0 
        right = m # 2
        while left <= right: # 0<
            partitionA = (left+right)//2 # 2
            partitionB = ((m+n+1)//2) - partitionA # 5-2 = 3

            leftA = float("-inf") if partitionA <= 0 else nums1[partitionA-1] # 1
            leftB = float("-inf") if partitionB <= 0 else nums2[partitionB-1] # 2

            rightA = float("inf") if partitionA >= m else nums1[partitionA] # 3
            rightB = float("inf") if partitionB >= n else nums2[partitionB] # inf

            if leftA > rightB: # 1 > inf
                right = partitionA-1
            elif leftB > rightA: # 2 > 3
                left = partitionA+1
            else:
                if total%2 != 0:
                    return max(leftA, leftB) # 
                else:
                    return (max(leftA, leftB) + min(rightA, rightB))/2 # 2.5
        return 0





























        # '''
        # left = 0
        # right = len(nums1)-1
        # total = len(nums1)+len(nums2)

        # while left <= right:
        #     mid1 = (left+right)//2
            
        #     mid2 = total//2 -1 - mid1

        #     maxLeftA = float("-inf") if mid1 < 0 or nums[mid1]
        #     minRightA = float("inf") if mid1+1 >= len(nums1) or nums1[mid+1]

        #     maxLeftB = float("-inf") if mid2 < 0 or nums[mid2]
        #     minRightB = float("inf") if mid2 >= len(nums2) or nums2[mid2+1]

        #     if minLeftA <= minRightB and minLeftB <= minRightB:
        #         if len(nums1)+len(nums2)%2 == 0:
        #             return max(maxLeftA,maxLeftB) + min(minRighttA,minRightB)/2
        #         else:
        #             return max(maxLeftA, maxLeftB)
        #     if maxLeftA > minRightB:
        #         right = mid1-1
        #     else:
        #         left = mid1+1
        #         0,1,3,4,5,9.  
        # 4/2 = 2        1,2,6,7,8.    11/2  5- (mid+1) -1. = 5-(3)-1 5-4=2


            
        # '''

        # left = 0
        # right = len(nums1)-1
        # total = len(nums1)+len(nums2)

        # while left <= right:
        #     mid1 = (left+right)//2
        #     mid2 = total//2 -1 - mid1

        #     maxLeftA = float("-inf") if mid1 < 0 else nums1[mid1]
        #     minRightA = float("inf") if mid1+1 >= len(nums1) else nums1[mid1+1]

        #     maxLeftB = float("-inf") if mid2 < 0 else nums2[mid2]
        #     minRightB = float("inf") if mid2+1 >= len(nums2) else nums2[mid2+1]

        #     if maxLeftA <= minRightB and maxLeftB <= minRightA:
        #         if total%2 == 0:
        #             return (max(maxLeftA,maxLeftB) + min(minRightA,minRightB))/2
        #         else:
        #             return max(maxLeftA, maxLeftB)
        #     if maxLeftA > minRightB:
        #         right = mid1-1
        #     else:
        #         left = mid1+1
        