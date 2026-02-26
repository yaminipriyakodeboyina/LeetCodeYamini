class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if len(nums) <= 1:
            return nums
        n = len(nums)
        temp1 = nums[0]
        i =0
        time = n if n%2!=0 else n//2
        while time>0:
            newIndex = i+k
            if newIndex >= len(nums):
                newIndex = newIndex % len(nums)
            temp2 = nums[newIndex]
            nums[newIndex] = temp1
            i = newIndex
            temp1 = temp2
            print(nums)
            time -=1






        # if len(nums)!=1:
        #     if len(nums)<k:
        #         k=k%len(nums)
        #     arr=nums[len(nums)-k:]
        #     for i in range(len(nums)-k-1,-1,-1):
        #         nums[i+k]=nums[i]
        #     for i in range(0,k):
        #         nums[i]=arr[i]
            