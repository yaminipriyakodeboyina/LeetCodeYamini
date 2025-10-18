class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        A={}
        for i in range(0,len(nums)):
            if nums[i] in A:
                return [i,A.get(nums[i])]
            else:
                comp=target-nums[i];
                A[comp]=i
        return []
        