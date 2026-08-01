class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:

#         '''
#         iterate i  over n:  O(n)
#             i not in nums:   O(1).  -> change nums list to set
#                 retrun i

#         return n

        


#         4,2,5,6 - 4
        
#         0,1,2,3

#         ieterate


#         1,2,3,4,5,6,7,8,9
#         -10,1,2,3,4,5,6,7,8

#         4,3,2,5

# O(n^2)


#         '''
#         # checked the solutions and now doing it closed book

#         isPresent_1 = False
#         n = len(nums)

#         for i in range(n):
#             if nums[i] == 1:
#                 isPresent_1 = True

#             if nums[i] <=0 or nums[i] > len(nums):
#                 nums[i] = 1
#         if not isPresent_1:
#             return 1

#         for i in range(n):

#             value = abs(nums[i])

#             if value == n:
#                 nums[0] = -abs(nums[0])
#             else:
#                 nums[value] = -abs(nums[value])
            
#         for i in range(1,n):
#             if nums[i] > 0:
#                 return i

#         if nums[0] > 0:
#             return n
#         return n+1


    # '''
    # 4   2   -1   1   -1   1
    # # 0   1   2   3   4   5

    # # 1 <= x <= n 
    # # '''
    # '''
    # n

    # iterate throught the nums
    # correct = nums[i]-1
    # if 1<= nums[i] <= n and nums[cottect_index] != nums[i]:
    #     swap nums[i] and nums[correct_index]
    # else:
    #     i+=1

    # ietarte over the nums:
    # return if nums[i] != i+1

    # return n+1
    # 0   1   2   3   4
    # 1   2   3   4   5
    # o(n)
    # O(1)

    # '''




        n = len(nums)
        i=0
        while i < n:
            correct_index = nums[i]-1

            if 1 <= nums[i] <= n and nums[i] != nums[correct_index]:
                nums[i], nums[correct_index] = nums[correct_index], nums[i]

            else:
                i+=1
        
        for i in range(n):
            if i+1 != nums[i]:
                return i+1
        return n+1
    
