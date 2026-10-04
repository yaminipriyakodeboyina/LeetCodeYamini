import heapq
class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        
        # def mergeSort(nums):
            
        #     if  len(nums) == 1:
        #         return [str(nums[0])]
        #     l = 0
        #     r = len(nums)-1

        #     mid = (l+r)//2

        #     left = mergeSort(nums[:mid+1])
        #     right = mergeSort(nums[mid+1:])
        #     return merge(left, right)


        # def merge(left, right):

        #     l, r = 0,0
        #     result = []
        #     while l < len(left) and r < len(right):
        #         if compare(left[l], right[r]):
        #             result.append(left[l])
        #             l += 1
        #         else:
        #             result.append(right[r])
        #             r += 1
                
        #     result.extend(left[l:])
        #     result.extend(right[r:])
            
        #     return result

        # def compare(a,b):
        #     if a+b > b+a:
        #         return True
        #     return False

        # ans  = mergeSort(nums)
        # return "".join(ans) if ans[0] != "0" else "0"



        
        def mergeSort(nums):

            if len(nums) == 1:
                return [str(nums[0])]
           
            l = 0
            r = len(nums)-1

            mid = (l+r)//2
            left = mergeSort(nums[:mid+1])
            right = mergeSort(nums[mid+1:])

            return merge(left, right)

        def merge(left, right):
            l = 0
            r = 0
            result = []
            
            while l < len(left) and r < len(right):
                
                if compare(left[l], right[r]):
                    result.append(left[l])
                    l+=1
                else:
                    result.append(right[r])
                    r+=1

            result.extend(left[l:])
            result.extend(right[r:])    
            return result

        def compare(a,b):
            if a+b > b+a:
                return True
            return False




        result = mergeSort(nums)
        return "".join(result) if result[0] != "0" else "0"


















        '''
       list of nums

       largest number

       Base
       [] return ""
       12,3
       return 312

       Break
       32,0,5
       return 5320
        TC: n(logn)
        quick sort is a inplace sort
        sc: O(1)

        MERGE SORT
        1. mergesort:
            one return 
            more than one elwmnt
            find the mid
            left = mergesort(nums[:mid])
            right = mergesort(nums[mid:])
            return merge(left, right)

        merge(left, right)
            iterate over left and right
            append the smaller to. result list

            return the result

        return mergeSort(nums)
       '''
                






