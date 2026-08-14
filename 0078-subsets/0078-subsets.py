class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
       

        def dp(start):
            if start == n:
                return
            
            for i in range(start, n):
                path.append(nums[i])
                result.append(path.copy())
                dp(i+1)
                path.pop()



        n = len(nums)
        path = []
        result = [[]]
        dp(0)
        return result

    