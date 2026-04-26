class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:


        ''''
        iterate throught the nums2
        if stack [-1] < num
        #   map[stack.pop()] = num
        #spend the stack
        
        #iterate through nums
        # fill the output
        '''
        stack = []
        map = {}
        result = []
        for num in nums2:
            while stack and stack[-1] < num:
                map[stack.pop()] = num
            stack.append(num)

        for num in nums1:
            if num in map:
                result.append(map[num])
            else:
                result.append(-1)
        return result




        # result = []
        # for i in range(len(nums1)):
        #     index = nums2.index(nums1[i])
        #     greatest = None
        #     for j in range(index+1, len(nums2)):
        #         if nums2[j] > nums1[i]:
        #             greatest = nums2[j]
        #             break
        #     if not greatest:
        #         result.append(-1)
        #     else:
        #         result.append(greatest)
        # return result













        # '''
        # declare result with -1
        # declase hash map fro nums 1
        # construct value to key map
        # interate over num2
        # do monotonic decrease:
        # while you do pop
        # check for if hashmap has ement and add values you are going to append
        # return the result
        # '''
        # # hashmap = {}
        
        # # stack = []
        
        # # for i in range(len(nums2)):
        # #     while stack and stack [-1] < nums2[i]:
        # #         hashmap[stack.pop()] = nums2[i]
        # #     stack.append(nums2[i])
        # # return [hashmap.get(val,-1) for val in nums1]
                
                