class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:


        '''
        left = 0
        right = len(s)-1

        while left < right:
            add the left and right 
            if sum > target
            right -= 1
            < target 
            left += 1
            == target
            return[left, right]
        Time complexity    O(n)
        Space complexity  O(1)
        '''

        left = 0
        right = len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                return [left + 1, right + 1]
            elif total > target:
                right -= 1
            else:
                left += 1
        return []











        # nums = numbers
        # left = 0
        # right =  len(nums)-1

        # while left < right:
        #     total = nums[left] + nums[right]
        #     if total == target:
        #         return [left+1, right+1]
        #     elif total > target:
        #         right -= 1
        #     else:
        #         left += 1
        # return -1
            


        # # '''
        # # 10

        # # 2,4,4,5,6,7
        # # '''



        # # # '''
        # # # p1 = 0
        # # # p2 = len(numbers)-1

        # # # while p1 < p2:
        # # #     twosum = numbers[p1] +numbers[p2]
        # # #     if twosum == target:
        # # #         retrun [p1+1, p2+1]
        # # #     elif twosum < target:
        # # #         p1 += 1
        # # #     else:
        # # #         p2 -= 1
        # # # return None
        # # # '''
        # # # p1 = 0 # 0.    2,7,11,14.  target = 9
        # # # p2 = len(numbers)-1  #1

        # # # while p1 < p2: # 0 < 3
        # # #     twosum = numbers[p1] + numbers[p2] # 2 +7 9 = 9
        # # #     if twosum == target:
        # # #         return [p1+1, p2+1] # [1, 2]
        # # #     elif twosum < target:
        # # #         p1 += 1
        # # #     else:
        # # #         p2 -= 1
        # # # return None

        # # # # TC O(n)
        # # # #  SC O(1)







        # # # # left = 0
        # # # # right = len(numbers)-1
        # # # # while left < right:
        # # # #     s =  numbers[left] + numbers[right]
        # # # #     if s == target:
        # # # #         return [left+1,right+1]
        # # # #     elif s > target:
        # # # #         right -= 1
        # # # #     else:
        # # # #         left += 1
        # # # # return None
