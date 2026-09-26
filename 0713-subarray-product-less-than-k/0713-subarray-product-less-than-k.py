class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        '''


        return atmostk(k-
        atmost()
        


        '''

        n = len(nums)
        left = 0
        product = 1        
        result = 0
        for i in range(n):
            product *= nums[i]

            while left<=i and product >= k:
                product /= nums[left]
                left += 1
            result += i-left+1
        return result

