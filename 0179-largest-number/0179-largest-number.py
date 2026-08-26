import heapq
class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        # if len(nums) == 0:
        #     return nums

        # def mergeSort(nums):
        #     if len(nums) == 0 :
        #         return [""]

        #     if len(nums) == 1 :
        #         return [str(nums[0])]
        #     mid = len(nums)//2
        #     left = mergeSort(nums[:mid])
        #     right = mergeSort(nums[mid:])
        #     return merge(left, right)

        # def merge(left, right):
        #     i,j = 0,0
        #     result = []
        #     while i< len(left) and j < len(right):
        #         if compare(left[i], right[j]):
        #             result.append(left[i])
        #             i += 1
        #         else:
        #             result.append(right[j])
        #             j += 1
        #     result.extend(left[i:])
        #     result.extend(right[j:])
        #     return result

        # def compare(a,b):
        #     if a+b >= b+a:
        #         return True
        #     else:
        #         return False

        # ansList = mergeSort(nums)
        # ans = "".join(ansList)
        # return '0' if ans[0] == '0' else ans


        if len(nums) == 0:
            return 0

        def mergeSort(nums):
            if len(nums) == 1:
                return [str(nums[0])]
            l = 0
            r = len(nums)
            mid =  (l+r)// 2
            left = mergeSort(nums[:mid])
            right = mergeSort(nums[mid:])
            return merge(left, right)

        def merge(left, right):
            l, r = 0,0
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

        def compare(left, right):
            return left + right > right + left
        
        ans =  mergeSort(nums)
        result = "".join(ans)
        return "0" if result[0] == "0" else result

        

        



        
        