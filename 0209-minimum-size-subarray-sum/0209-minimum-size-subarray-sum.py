class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:



        '''
        +ve int nums

        +ve target

        min length if a subarray

        sum >= target

        2,3,1,4,5

        iterate over the elemnts
            add total

            while total > target:
                recond min
                sub nums[left]
                left+=1
        return result

        TC O(n)
        SC O(1)


        '''
        n = len(nums)

        if not nums:
            return 0

        result = float("inf")
        left = 0
        total = 0
        for i in range(n):
            total += nums[i]
            
            while total >= target:
                result = min(result, i-left+1)
                total -= nums[left]
                left += 1
        return result if result != float("inf") else 0















        

#         '''
#         sum >= target

#         min length

#         iterate over the nums:
#             increase the right
#             cal sum
#             while sum >= target
#                 shrink to invalidate
#                 save min length for valid subarray

#         return min_length

#         retur 0 if no such subarray

#         TC O(n)
#         SC O(1)

#         '''
#         if not nums:
#             return 0

#         total = 0
#         left = 0
#         result = float("inf")
        
#         for i in range(len(nums)):    
#             total += nums[i]

#             while total >= target:
#                 result = min(result, i-left+1)
#                 total -= nums[left]
#                 left += 1
#         return result if result != float("inf") else 0

        










# #         iterate over the nums
# #         add to teh total sum, till >= sum

# #         when  totak_sum >= sym:
# #             increamet start to male the window invalid
# #             in trhis process store min_lenth in every loop
# #         continue loop adding nums to total_sum
# #         '''

        
        
        
        
        
        
        
        
# #         '''
# #         curr_sum = 0
# #         iterate over nums:
# #         add to curr_sum
# #         if curr_sum >= target
# #         loop till make the window invalid by incrementing start
# #         cal min_length if window valid and has min_length
# #         and continue with add to window
# #         return min_length
# #         '''




# #         if len(nums) < 1:
# #             return 0
# #         i = 0 
# #         j = 0
# #         s = 0
# #         result = float("inf")

# #         while j < len(nums):
# #             s += nums[j]
# #             if s >= target:
# #                 while s >= target:
# #                     result = min(result, j-i+1)
# #                     s -= nums[i]
# #                     i += 1
# #             j += 1
# #         return 0 if result == float("inf") else result
            
# # # i,j,s,r- 0,0,0,f
# # # i,j,s,r- 0,1,2,f
# # # i,j,s,r- 0,2,5,f
# # # i,j,s,r- 0,3,6,f
# # # i,j,s,r- 0,3,8,f - 1,4,6,4
# # # i,j,s,r- 1,4,10,4 - 3,5,6,3
# # # i,j,s,r- 3,5,10,3 - 4,5,9,3
# # # i,j,s,r- 4,5,7,2 - 5,5,3,2
# # # 5,6,3,2



        