class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        # Brute force O(n^2)
        # 
        '''
        iterate through the array
        see if the previous number exist?
        # if yes, go to next number
        # else count the consectivenumbers abd check how many in array annd keep the max
        '''
        result = 0 # 0
        numSet = set(nums) # 100, 4, 200, 1, 3, 2
        for num in numSet: # 
            if num-1 not in numSet: # 
                consecutiveNum = num # 100
                while consecutiveNum in numSet: # 4
                    consecutiveNum+=1 # 5
                result = max(result, consecutiveNum-num) # 5-1 = 4
        return result # 4

















        # # iterate through the array
        # # check for the previous number if it is present
        #     # skip
        # # else
        #     # while :
        #         # count the longest
        # # return the longest
        # s = set(nums)
        # result =0
        # for num in s:
        #     count = 0
        #     if num-1 not in s:
        #         count += 1
        #         curr = num
        #         while curr+1 in s:
        #                 count+=1
        #                 curr=curr+1

        #         result = max(count, result)
        # return result

        # # longest_streak = 0
        # # num_set = set(nums)

        # # for num in num_set:
        # #     if num - 1 not in num_set:
        # #         current_num = num
        # #         current_streak = 1

        # #         while current_num + 1 in num_set:
        # #             current_num += 1
        # #             current_streak += 1

        # #         longest_streak = max(longest_streak, current_streak)

        # # return longest_streak




        