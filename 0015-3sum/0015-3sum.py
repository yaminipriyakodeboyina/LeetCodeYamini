class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:


        '''
        nums[i] + nums[j] = - nums[k]
        nums.sort()
        iterate over the nubers:
            i nums[i] == nums[i-1]
            target = - nums[i]

            two sum(i+1:)

            while left < right

            left += 1
            nums[left] != nums[left -1]

        O(n^2+nlogn)
        sc O(1)
        '''

        nums.sort()
        n = len(nums)
        result = []
        for i in range(n):

            if i > 0 and nums[i-1] == nums[i]:
                continue
            
            target = -nums[i]

            left = i+1
            right = n-1

            while left < right:
                total = nums[left] + nums[right]
                if total == target:
                    result.append([nums[i], nums[left], nums[right]])
                    while left+1 < n and nums[left+1] == nums[left]:
                        left += 1
                    left += 1
                    
                elif total > target:
                    right -= 1
                else:
                    left += 1
        return result
















        
        # # a + b + c = 0
        # # a + b = -c
        # #  sort the nums. 
        # # loop through all elements
        #     # set -nums[i] as target   
        #     # call two sum with two ponters to find the other elements, i
        #     #  avoid duplicates by ignoring duplicate  elements
        # # sort the array
        # # a+b+c =0
        # # b+c = -a
        # # 


        # def twoSum(target, index):
        #     left, right = index, len(nums)-1
        #     while left < right:
        #         if nums[left] + nums[right] == target:
        #             result.append([nums[index-1], nums[left], nums[right]])
        #             while left+1 < len(nums) and nums[left] == nums[left+1]:
        #                 left += 1
        #             left += 1
        #         elif nums[left] + nums[right] < target:
        #             left += 1
        #         else:
        #             right -= 1
            
        # result = []
        # nums.sort()
        # i=0
        # while i < len(nums):
        #     twoSum(-nums[i], i+1)
        #     while i+1 < len(nums) and nums[i] == nums[i+1]:
        #         i+=1
        #     i+=1
        # return result

