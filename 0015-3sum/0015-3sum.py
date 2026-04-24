class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # a + b + c = 0
        # a + b = -c
        #  sort the nums. 
        # loop through all elements
            # set -nums[i] as target   
            # call two sum with two ponters to find the other elements, i
            #  avoid duplicates by ignoring duplicate  elements
        # sort the array
        # a+b+c =0
        # b+c = -a
        # 


        def twoSum(target, index):
            left, right = index, len(nums)-1
            while left < right:
                if nums[left] + nums[right] == target:
                    result.append([nums[index-1], nums[left], nums[right]])
                    while left+1 < len(nums) and nums[left] == nums[left+1]:
                        left += 1
                    left += 1
                elif nums[left] + nums[right] < target:
                    left += 1
                else:
                    right -= 1
            
        result = []
        nums.sort()
        i=0
        while i < len(nums):
            twoSum(-nums[i], i+1)
            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i+=1
            i+=1
        return result

