class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:


        '''
        dict and keet the value wanted and the index

        ietarte over the nums
            if num in dict:
                retrun [i, dict[num]]
            cal wated and add dict[wanted] = i
        '''

        complement = dict()

        for i, num in enumerate(nums):
            if num in complement:
                return [complement[num], i]
            complement[target-num] = i
        return -1



        # '''
        # target 
        # not sorted

        # 1,2,3,5
        # target 4

        # complement      index
        # 3 - 0               2 - 3
        # 2 - 1
        # (0,2)
        # O(n)
        # O(n)
        # '''

        # compliment = {}

        # for i, num in enumerate(nums):

        #     if num in compliment:
        #         return [compliment[num], i] 
        #     compliment[target-num] = i

        # return None















        # # edge: return None if no solution
        # # brute force- TC: O(n^2) SC: O(1)
        # # Use 1 loop and hash map to store secondvalue and index of first value
        # #  TC: O(n) Sc: O(n)
        # # nums = [2,7,11,15] target = 9
        # if len(nums) <= 1:  # 4
        #     return None
        # secondStore = {} # {7 - 0, }
        # for i in range(len(nums)): # i = 1
        #     if nums[i] not in secondStore: # 
        #         secondStore[target - nums[i]] = i # 7 - 0
        #     else:
        #         return [secondStore[nums[i]], i] # [0, 1]
        # return None

