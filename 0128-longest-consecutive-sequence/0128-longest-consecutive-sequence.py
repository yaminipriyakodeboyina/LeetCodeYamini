class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # iterate through the array
        # check for the previous number if it is present
            # skip
        # else
            # while :
                # count the longest
        # return the longest
        # s = set(nums)
        # result =0
        # for i in range(len(nums)):
        #     count = 0
        #     if nums[i]-1 not in s:
        #         count += 1
        #         curr = nums[i]
        #         while curr+1 in s:
        #                 count+=1
        #                 curr=curr+1

        #         result = max(count, result)
        # return result

        longest_streak = 0
        num_set = set(nums)

        for num in num_set:
            if num - 1 not in num_set:
                current_num = num
                current_streak = 1

                while current_num + 1 in num_set:
                    current_num += 1
                    current_streak += 1

                longest_streak = max(longest_streak, current_streak)

        return longest_streak




        