class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        n = len(nums)
        count = defaultdict(int)
        total = 0
        count[0] = 1
        result = 0

        for i in range(n):
            total += nums[i]
            if total - k in count:
                result += count[total-k]
            count[total] += 1
        return result
            




#         '''
#         sub array sum = k

#         return no of subarrays

#         nums 
#         clarifying questions:
#         yes positives, negetives and 0

#         yes, there are duplicates
#         yes, return for duplicates
#         k always be positive? it is iteger

#         nums atleast 1 element

#         brute force:
#         O(n^2)

#         calculating contiguous sums is repetitive part

#         iterate over the nums
#         calculate presum
#         if presum-k  in dict:
#             add the value to the result
#         add this presum in the dict for the future subarray ditection
#         return result

#         TC O(n) SC O(n)

#         1,2,3,4
        
#         '''

#         def cal_no_of_subarray_with_Ksum(nums):

#             presum_store = defaultdict(int)
#             presum_store[0] = 1
#             presum = 0
#             result = 0
#             for num in nums:
#                 presum += num
#                 if presum - k in presum_store:
#                     result += presum_store[presum - k]
#                 presum_store[presum] += 1
#             return result

#         '''
#         2,5,3,7,8

#         k = 8

#         index   num     presum      presum-k    result      presum_store       
#                           0                         0               0-1
#         0       2         2             -6                          2-1
#         1       5         7             -1                          7-1
#         2       3         10             2          1               10-1
#         3       7         17             9                          17-1
#         4       8         25             17         2               25-1
#         5

#         return 2

#         '''

        




























#         '''
#         dict {0-1}
#         iterate over nums:
#             cal prefixsum[i]
#             if prefixsum[i]-k in dict:
#                 result += dict[prefixsum[i]-k]
#             dict[prefixsum[i]] +=1
#         return result
#         '''





#         '''
#         presum and maps
#         total - x = k
#         totak -k = x
#         maps = {}
#         total = 0
#         for i in range(len(nums)):
#             total += nums[i]
#             if total -k in maps:
#                 count += maps[total-k]
#             maps[total] = maps.get(total,0)+1
#         return count
#         '''
# #       nums = [1,2,3], k = 3
#         map = {} #0:1, 1:1, 3:1
#         map[0] = 1 
#         total = 0
#         count = 0
#         for i in range(len(nums)): # 3
#             total+=nums[i] # 6
#             if total-k in map: # 0 
#                 count += map[total-k] # 2
#             map[total] =map.get(total,0)+1 
#         return count

# #TC O(N) SC O(n)
#         # '''
#         # sliding window
#         # '''
#         # left = 0
#         # right = 0
#         # total = nums[0]
#         # count =0
#         # for right in range(len(nums)):
#         #     while total > k:
#         #         total -= nums[i]


#         # # '''
#         # # negative
#         # # O(n^2)
#         # # presum
#         # # store in map
#         # # total-presum 
#         # # count += 1
#         # # return count
#         # # '''
#         # # total = 0
#         # # count = 0
#         # # map = dict()
#         # # map[0] = 1 # (0-2), (1-1)  total - x = k
#         # # for i in range(len(nums)): #  -1, 0
#         # #     total += nums[i] # 0
#         # #     diff = total - k  # 0
#         # #     if diff in map: # 0
#         # #         count += map[diff] # 1
#         # #     map[total] = map.get(total,0)+1 # 
#         # # return count # 2











#         # # # '''
#         # # # sliding window
#         # # # 1,1,1
#         # # # 1,2,3
#         # # # 1, -30, 1

#         # # # 1,1,1.  1
#         # # # 1, 2, 3

#         # # # 0-1, 2-1. 3-1
#         # # # map = dict()
#         # # # total = 0
#         # # # for i in range(len(nums)):
#         # # #     total += nums[1]
#         # # #     if total -k in map:
#         # # #         count += map[total=k]
            
#         # # #     map[total] = map.get(total,0) + 1 

#         # # # return count
        
#         # # # '''
#         # # # # 1,1,1
#         # # # map = dict() # {}
#         # # # map[0] = 1
#         # # # count = 0 # 0
#         # # # total = 0 # 0
#         # # # for i in range(len(nums)): # 2
#         # # #     total += nums[i]  #3
#         # # #     if total-k in map: # 
#         # # #         count += map[total-k] # 2
            
#         # # #     map[total] = map.get(total,0) + 1   # (0-1), 1-1, 2-1

#         # # # return count