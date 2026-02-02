class Solution:
    def check(self, nums: List[int]) -> bool:
        drop =0
        for i in range(len(nums)-1):
            if nums[i] > nums[i+1]:
                drop +=1
            if drop > 1:
                return False

        if nums[0] < nums[-1]:
            drop +=1
        return drop <=1
            