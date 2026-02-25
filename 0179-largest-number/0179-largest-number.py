import heapq
class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        if len(nums) == 0:
            return nums

        def mergeSort(nums):
            if len(nums) == 0 :
                return [""]

            if len(nums) == 1 :
                return [str(nums[0])]
            mid = len(nums)//2
            left = mergeSort(nums[:mid])
            right = mergeSort(nums[mid:])
            return merge(left, right)

        def merge(left, right):
            i,j = 0,0
            result = []
            while i< len(left) and j < len(right):
                if compare(left[i], right[j]):
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1
            result.extend(left[i:])
            result.extend(right[j:])
            return result

        def compare(a,b):
            if a+b >= b+a:
                return True
            else:
                return False

        ansList = mergeSort(nums)
        ans = "".join(ansList)
        return '0' if ans[0] == '0' else ans
        



        
        