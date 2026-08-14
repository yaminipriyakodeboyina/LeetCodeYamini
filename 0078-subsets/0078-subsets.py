class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
       

        def dp(start):

            result.append(path.copy())
            for i in range(start, n):
                path.append(nums[i])
                dp(i+1)
                path.pop()



        n = len(nums)
        path = []
        result = []
        dp(0)
        return result

    