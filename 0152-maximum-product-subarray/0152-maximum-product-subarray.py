class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        '''
        empty return -1
        +ve, -ve, 0
        max_prod
        min_prod

        refresh or continue

        ietarte over the elements:
            max prod = (maxprod*v, min*v, v)
            min_prod = min(maxpod*v, minprod*v, v)

        return the max_product
        Time complexity = O(n)
        space comnplexity O(1)
        '''
        max_prod = nums[0]
        min_prod = nums[0]
        result = max_prod
        for i in range(1,len(nums)):
            temp_max_prod = max(max_prod*nums[i], nums[i], min_prod*nums[i]) 
            min_prod = min(max_prod*nums[i], nums[i], min_prod*nums[i])
            max_prod = temp_max_prod
            result = max(max_prod, result)
        return result

        '''
        2, -1, 3, -6

        max_prod    min_prod    temp_max
            2           2           
            -1          -2            -1
             3           -6              3
             36             -18              36
        

        '''

        