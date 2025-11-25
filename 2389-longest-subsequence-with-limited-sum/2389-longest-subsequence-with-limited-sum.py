class Solution:
    def answerQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        
        def binarySearch(nums, target):
            left =0
            right = len(nums)-1
            
            while left <= right:
                mid = (left + right)//2
                
                if nums[mid] > target:
                    right = mid - 1
                else:
                    left = mid + 1
            return left
        
        
        nums.sort()
        for i in range(1,len(nums)):
            nums[i] = nums[i-1] + nums[i]
        print(nums)
        ans = [] 
        for query in queries:
            # ans.append(bisect.bisect_right(nums, query))
            ans.append(binarySearch(nums, query))
        return ans
            
        