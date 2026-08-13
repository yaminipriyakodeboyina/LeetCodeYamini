class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:

        '''
        iterate over the numbers:
            calculate the presum
            x = ((presum%k)+k)%k
            check if the x in dict
                calculate the distance if it > =2 return True
            else:
                store the x in dict with index i
            
        return False
        
        '''

        prefix = 0
        mod_dict = {}
        mod_dict[0] = -1
        for i in range(len(nums)):
            prefix += nums[i]

            mod = ((prefix % k)+k)%k

            if mod in mod_dict:
                if i -  mod_dict[mod] >= 2:
                    return True
            else:
                mod_dict[mod] = i
        return False

        '''
        2,3,5,4. -  6
        i   prefix  mod     mod_dict    
                             0 - -1
        0     2     2       2- 0
        1     5     1       1-1
        2     10    4       4-2
        3     14            TRUE
        '''




        