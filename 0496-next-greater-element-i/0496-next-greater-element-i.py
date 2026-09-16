class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:

        id = dict()
        for i, num in enumerate(nums1):
            id[num] = i

        stack = []
        n = len(nums1)
        ans = [-1]*n

        for num in nums2:
            while stack and stack[-1] < num:
                element = stack.pop()
                if element in id:
                    ans[id[element]] = num
            stack.append(num)

        return ans

        ''' 
        
        num1 subset nums2

        nums1[i] == nums2[j]


        2   4   1   

        2   6   1   4


        2 - 0
        4 - 1
        1 - 2

        stack 6 
        0   1   2
        6   -1   4
        
        
        
        
        
        
        
        
        nums1 is the suset of nums2







        nums1 - 4,2,3,1,5
        nums2 - 6,3,1,5,2,7,4
        1-5
        3-5
        5-7
        2-7
        6-7
        4- -1
        7, -1
        7,4
        

        


        '''

#         '''
#         Monotonic stack


#         min monotomic stack
#         interate and fid next greatest for all the nums2 elements
#         if any elemnts left in stack there , -1
#         '''
#         stack = []
#         next_greatest = {}
#         for num in nums2:
#             while stack and stack[-1] < num:
#                 next_greatest[stack.pop()] = num
#             stack.append(num)
#         while stack:
#             next_greatest[stack.pop()] = -1

#         for i, num in enumerate(nums1):
#             nums1[i] = next_greatest[num]

#         return nums1




# # [2, 4, 5] [2,4, 5, 1]. [4,5,-1]

#         # ''''
#         # iterate throught the nums2
#         # if stack [-1] < num
#         # #   map[stack.pop()] = num
#         # #spend the stack
        
#         # #iterate through nums
#         # # fill the output
#         # '''
#         # stack = []
#         # map = {}
#         # result = []
#         # for num in nums2:
#         #     while stack and stack[-1] < num:
#         #         map[stack.pop()] = num
#         #     stack.append(num)

#         # return [map.get(num, -1) for num in nums1]




#         # # result = []
#         # # for i in range(len(nums1)):
#         # #     index = nums2.index(nums1[i])
#         # #     greatest = None
#         # #     for j in range(index+1, len(nums2)):
#         # #         if nums2[j] > nums1[i]:
#         # #             greatest = nums2[j]
#         # #             break
#         # #     if not greatest:
#         # #         result.append(-1)
#         # #     else:
#         # #         result.append(greatest)
#         # # return result













#         # # '''
#         # # declare result with -1
#         # # declase hash map fro nums 1
#         # # construct value to key map
#         # # interate over num2
#         # # do monotonic decrease:
#         # # while you do pop
#         # # check for if hashmap has ement and add values you are going to append
#         # # return the result
#         # # '''
#         # # # hashmap = {}
        
#         # # # stack = []
        
#         # # # for i in range(len(nums2)):
#         # # #     while stack and stack [-1] < nums2[i]:
#         # # #         hashmap[stack.pop()] = nums2[i]
#         # # #     stack.append(nums2[i])
#         # # # return [hashmap.get(val,-1) for val in nums1]
                
                