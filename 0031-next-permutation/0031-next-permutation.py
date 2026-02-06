class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def reverse(original, f):
            l = len(original)-1
            while (f< l):
                original[f], original[l] = original[l], original[f]
                f +=1
                l -= 1
            return original




        def rotateList(original, i):
            for j in range(len(original)-1, i, -1):
                if original[i]< original[j]:
                    break
            original[i], original[j] = original[j], original[i]
            return reverse(original, i+1)
                

        if len(nums) ==1:
                return nums
        for i in range(len(nums)-1,0, -1):
            if nums[i] > nums[i-1]:
                return rotateList(nums, i-1)
                
        return reverse(nums, 0)
        
        
        
        # f=0
        # for i in range(len(nums)-1,0,-1):
        #     if nums[i]>nums[i-1]:
        #         f=1
        #         break
        # if f==0:
        #     nums.reverse()
        # else:
        #     s=0
        #     for j in range(i,len(nums)):
        #         if nums[i-1]<nums[j]:
        #             s=j
        #     nums[i-1],nums[s]=nums[s],nums[i-1]
        #     p=i
        #     q=len(nums)-1
        #     while(p<q):
        #         nums[p],nums[q]=nums[q],nums[p]
        #         p=p+1
        #         q=q-1
        #      # return nums[0:i]+r[::-1]
                
        
        