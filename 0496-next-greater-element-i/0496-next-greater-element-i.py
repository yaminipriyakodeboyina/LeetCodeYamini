class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:


        '''
        nums1, num2

        num1 < nums2

        iterate over the nums1:
            index[num1[i]] = i

        iterate over the nums2:
            while stack and stack[-1] >nums:
                stack.pop()
                result [index[num] ] = poppped value
            stack.append(nums2[i])
        return ans

        time compelxity n. n = nums1 m = nums2

        space complexity O(n)

        '''
        index = {}
        for i in range(len(nums1)):
            index[nums1[i]] = i

        stack = []
        n = len(nums1)
        result = [-1]*n
        for num in nums2:
            while stack and stack[-1] < num:
                value = stack.pop()
                if value in index:
                    result[index[value]] = num
            stack.append(num)
        return result

        

        