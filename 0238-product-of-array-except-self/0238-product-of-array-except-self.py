class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:



        '''
        forward table 

        cal backward table
            and multiple with forwad for result
        return result
        2,3,4,5
        1,2,6,24,60
        sufix = 1
        sufix = 1*5
                30,24

        '''
        n = len(nums)
        prefix = [1]*n
        result = [1]*n
        for i in range(1,n):
            prefix[i] = prefix[i-1]*nums[i-1]
        
        for i in range(n-1, -1, -1):
            if i == n-1:
                sufix = 1
                result[i] = prefix[i]
            else:
                sufix *= nums[i+1]
                result[i] = prefix[i]*sufix
        return result







        # prefix_product = 1
        # n = len(nums)
        # ans = [1]*n
        
        # for i in range(n):
        #     ans[i] = prefix_product
        #     prefix_product *= nums[i]

        # suffix_product = 1
        # for i in range(n-1,-1,-1):
        #     ans[i] *= suffix_product
        #     suffix_product *= nums[i]
        # return ans



        # # '''
        # # 1,2,3,4
        # # 1,1,2,6
        # # 24,12,8,6      
        # # 24,12,8,6
        # # 1,2,6,24
        # # 1,24,12,4

        # # '''
        # # left2right = []
        # # right2left = []
        # # n = len(nums)
        # # for i in range(len(nums)):
        # #     if not left2right:
        # #         left2right.append(nums[i])
        # #     else:
        # #         left2right.append(left2right[-1]*nums[i])
            
        # #     if not right2left:
        # #         right2left.append(nums[n-1-i])
        # #     else:
        # #         right2left.append(right2left[-1]*nums[n-1-i])
        
        # # right2left = right2left[::-1]
        # # for i in range(n):
        # #     result = 1
        # #     if i-1 >= 0:
        # #         result *= left2right[i-1]
        # #     if i+1 <= n-1:
        # #         result *= right2left[i+1]
        # #     nums[i] = result
        
        # # return nums

            




        # # # '''
        # # # 1,2,3,4
        # # # 1, 2, 6, 24
        # # # 24,24,12,4
        # # #     12   8   6
        # # # for i in range(len(nums)):
        # # #     prod *= nums[i]
        # # #     result.append(prod)
        # # # prod = 1
        # # # for i in range(len(nums), -1, -1):
        # # #    if i-1 > 0:
        # # #         result[i] = result[i-1] * prod
        # # #     else:
        # # #         result[i] =  prod
        # # #    prod *= nums[i]
        # # # return result
        # # # '''
        # # # prod = 1
        # # # ans = []
        # # # for i in range(len(nums)):
        # # #     prod *= nums[i]
        # # #     ans.append(prod)

        # # # prod = 1

        # # # for i in range(len(nums)-1, -1, -1):
        # # #     if i-1 >= 0:
        # # #         ans[i] = ans[i-1] * prod
        # # #     else:
        # # #         ans[i] = prod
        # # #     prod *= nums[i]
        # # # return ans

        