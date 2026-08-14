class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
       
        def dp(start):

            result.append(path.copy())
            for i in range(start, n):
                if i-1 >= start and nums[i-1] == nums[i]:
                    continue
                path.append(nums[i])
                dp(i+1)
                path.pop()


        nums.sort()
        n = len(nums)
        path = []
        result = []
        dp(0)
        return result


       

        # def backtracking(index):
        #     result.append(path[:])
        #     if index >= len(nums):
        #         return
        #     for i in range(index, len(nums)):
        #         if i != index and nums[i] == nums[i-1]:
        #             continue
        #         path.append(nums[i])
        #         backtracking(i+1)
        #         path.pop()
            

        # nums.sort()
        # result = []
        # path = []
        # backtracking(0)
        # return result
        