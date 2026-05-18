class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:    
        # def mergeSort(nums):
        #   len(nums) <= 1:
        #       return nums
        #   l = 0
        #   right = len(nums)
        #   mid = l+r//2
        #   left mergeSort(nums[:mid])
        #   right = mergeSort(nums[mid:])
        #   merge(left, right)
        '''
        # def merge(nums)
        #   l1 = 0
        #   l2 = 0
        #   result = []
        #   while l1 < len(nums1) and l2 < len(nums2):
        #       if nums1[l1] < nums2[l2]:
        #           result.append(nums1[l1])
        #           l1 +=1
        #       else
                    result.append(nums2[l2])
                    l2 +=1
            return result
        '''

        # def mergeSort(nums):
        #     if len(nums) <= 1:
        #         return nums
        #     l = 0
        #     r = len(nums)
        #     mid = (l+r)//2
        #     left = mergeSort(nums[:mid])
        #     right = mergeSort(nums[mid:])
        #     return merge(left, right)

        # def merge(nums1, nums2):
        #     l1 =0
        #     l2 = 0
        #     result = []
        #     while l1 < len(nums1) and l2 < len(nums2):
        #         if nums1[l1] < nums2[l2]:
        #             result.append(nums1[l1])
        #             l1 += 1
        #         else:
        #             result.append(nums2[l2])
        #             l2 += 1

        #     result.extend(nums1[l1:])
        #     result.extend(nums2[l2:])
        #     return result
        # return mergeSort(nums)


        # # def mergeSort(nums):
        # #     if len(nums) <= 1:
        # #         return nums
        # #     mid = len(nums) // 2

        # #     left = mergeSort(nums[:mid])
        # #     right = mergeSort(nums[mid:])
        # #     return merge(left, right)

        # # def merge(left, right):
        # #     i,j = 0,0 
        # #     result = []        
        # #     while i < len(left) and j < len(right):
        # #         if left[i] <= right[j]:
        # #             result.append(left[i])
        # #             i += 1
        # #         else:
        # #             result.append(right[j])
        # #             j += 1
        # #     result.extend(left[i:])    
        # #     result.extend(right[j:]) 
        # #     return result

        # # return mergeSort(nums)

        # # def merge(left, right):
        # #     i , j = 0 , 0
        # #     result = []
        # #     while i < len(left) and j < len(right):
        # #         if left[i] <= right[j]:
        # #             result.append(left[i])
        # #             i += 1
        # #         else:
        # #             result.append(right[j])
        # #             j += 1
        # #     result.extend(left[i:])
        # #     result.extend(right[j:])
        # #     return result

        # # return mergeSort(nums)

        '''
        heapsort

        def heapify(i, size):
            left = 2*i+1
            right = 2*i+2
            i = largest
            if left < n and nums[left] > nums[largest]:
                largest = left
            if right < n and nums[right] > nums[largest]:
                largest = right
            if largest != i:
                nums[largest], nums[i] = nums[i], nums[largest]
                heapify(largest, size)

        build the heap
        for i in range(n/2-1,-1,-1):
            heapify(i, n)
        extract

        for end in range(n-1, -1,-1):
            nums[0], nums[end] = nums[end], nums[0]
            heapify(0, end)
        return nums
        '''
        def heapify(i, n):
            largest = i

            left = 2*i+1
            right = 2*i+2

            if left < n and nums[left] > nums[largest]:
                largest = left

            if right < n and nums[right] > nums[largest]:
                largest = right
        
            if largest != i:
                nums[i], nums[largest] = nums[largest], nums[i]
                heapify(largest, n)


        n = len(nums)
        for i in range((n//2)-1, -1, -1):
            heapify(i, n)

        for end in range(n-1, -1, -1):
            nums[end], nums[0] = nums[0], nums[end]
            heapify(0, end)

        return nums

        


        