class Solution:
    def jump(self, nums: List[int]) -> int:
        far = 0
        end = 0
        steps = 0
        for i in range(len(nums)):
            far = max(far, i+nums[i])
            if i >= len(nums)-1:
                break
            if i == end:
                end = far
                steps +=1
                far = 0
        return steps

        