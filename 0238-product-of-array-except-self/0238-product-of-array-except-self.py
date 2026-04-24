class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        '''
        1,2,3,4
        1, 2, 6, 24
        24,24,12,4
            12   8   6
        for i in range(len(nums)):
            prod *= nums[i]
            result.append(prod)
        prod = 1
        for i in range(len(nums), -1, -1):
           if i-1 > 0:
                result[i] = result[i-1] * prod
            else:
                result[i] =  prod
           prod *= nums[i]
        return result
        '''
        prod = 1
        ans = []
        for i in range(len(nums)):
            prod *= nums[i]
            ans.append(prod)

        prod = 1

        for i in range(len(nums)-1, -1, -1):
            if i-1 >= 0:
                ans[i] = ans[i-1] * prod
            else:
                ans[i] = prod
            prod *= nums[i]
        return ans

        