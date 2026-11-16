class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:


        '''
        a + b + c = 0

        a+b = -c

        2 sum with target  -c

        sort 
        iterate over the nums
         = nums[i]

        if a+b > -c. 
            decremet j
        elif  <
            increament a
        else:
         

         dict
        '''
        def twoSum(index, target):
            end = len(nums)-1
            start = index+1
           
            while start < end:
                total = nums[start]+ nums[end]
                if target < total:
                    end -= 1
                elif target > total:
                    start += 1
                else:
                    result.append([nums[index], nums[start], nums[end]])
                    start += 1
                    while start < end and nums[start] == nums[start-1]:
                        start += 1
            
        nums.sort()

        result = []
        n = len(nums)

        for i in range(len(nums)-2):
            if nums[i] > 0:
                break

            if i > 0 and nums[i-1] == nums[i]:
                continue
            twoSum(i, -nums[i])
        
        return result









        