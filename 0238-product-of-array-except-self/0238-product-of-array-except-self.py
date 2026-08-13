class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:



        prefix_product = 1
        n = len(nums)
        ans = [1]*n
        
        for i in range(n):
            ans[i] = prefix_product
            prefix_product *= nums[i]

        suffix_product = 1
        for i in range(n-1,-1,-1):
            ans[i] *= suffix_product
            suffix_product *= nums[i]
        return ans



        # '''
        # 1,2,3,4
        # 1,1,2,6
        # 24,12,8,6      
        # 24,12,8,6
        # 1,2,6,24
        # 1,24,12,4

        # '''
        # left2right = []
        # right2left = []
        # n = len(nums)
        # for i in range(len(nums)):
        #     if not left2right:
        #         left2right.append(nums[i])
        #     else:
        #         left2right.append(left2right[-1]*nums[i])
            
        #     if not right2left:
        #         right2left.append(nums[n-1-i])
        #     else:
        #         right2left.append(right2left[-1]*nums[n-1-i])
        
        # right2left = right2left[::-1]
        # for i in range(n):
        #     result = 1
        #     if i-1 >= 0:
        #         result *= left2right[i-1]
        #     if i+1 <= n-1:
        #         result *= right2left[i+1]
        #     nums[i] = result
        
        # return nums

            




        # # '''
        # # 1,2,3,4
        # # 1, 2, 6, 24
        # # 24,24,12,4
        # #     12   8   6
        # # for i in range(len(nums)):
        # #     prod *= nums[i]
        # #     result.append(prod)
        # # prod = 1
        # # for i in range(len(nums), -1, -1):
        # #    if i-1 > 0:
        # #         result[i] = result[i-1] * prod
        # #     else:
        # #         result[i] =  prod
        # #    prod *= nums[i]
        # # return result
        # # '''
        # # prod = 1
        # # ans = []
        # # for i in range(len(nums)):
        # #     prod *= nums[i]
        # #     ans.append(prod)

        # # prod = 1

        # # for i in range(len(nums)-1, -1, -1):
        # #     if i-1 >= 0:
        # #         ans[i] = ans[i-1] * prod
        # #     else:
        # #         ans[i] = prod
        # #     prod *= nums[i]
        # # return ans

        