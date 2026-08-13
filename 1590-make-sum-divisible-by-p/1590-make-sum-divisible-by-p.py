class Solution:
    def minSubarray(self, nums: List[int], p: int) -> int:

        '''
        total_sum = sum(nums)
        if total_sum divisible by pr return 0
        need = tota_sum % p

        remove need
        0:-1
        iterate over nums
            cal val = presum += nums[i] % p
            if val - need  in dict
            cal length i-dict[val - need] +1, save min
            dict[val] = i
        return min_value



        '''




        '''
        1,2,3,4,5,1 - 16
        1-0
        3,4,8,10

        3,1,4,2 - 10 %6 = 4

        3, 

        3-0
        calculate total and find the modulo of p; that give me smallest sum to remove
        '''
        # target

        # # num     total_sumx
        #  3         (0+3)%6 = 3
        #  1         (3+1)%6 = 4
        #  4          (4+4)%6 = 2
        #  2          (2+2)%6 = 4

        # tarhet = 4%6 = 4

        # i   current_sum     needed                 min_len     mod_map
        # 0       3          (3-4+6)%6 = 5             4         0: -1, 3: 0
        # 1       4           (4-4+6)%6=0              2          4: 3
        # 2       2           (2-4+6)%6=4              1          2:2
        # 3       4           0                        1          
    

              


        # # n = len(nums)

        # # total_sum = 0

        # # for num in nums:
        # #     total_sum = (total_sum + num) % p

        # # target = total_sum % p

        # # if target == 0:
        # #     return 0

        # # mod_map = {}

        # # mod_map[0] = -1

        # # current_sum = 0

        # # min_len = n

        # for i in range(n):
        #     current_sum = (current_sum + nums[i]) % p

        #     needed = (current_sum - target + p) % p

        #     if needed in mod_map:
        #         min_len = min(min_len, i-mod_map[needed])
            
        #     mod_map[current_sum] = i
        # return -1 if min_len == n else min_len









        total = sum(nums)

        if total % p == 0:
            return 0

        mod = ((total % p)+p)%p

        result = len(nums)

        prefix = 0
        
        mod_dict = {}
        mod_dict[0] = -1

        for i in range(len(nums)):

            prefix += nums[i]

            prefix_mod = ((prefix % p)+p)%p
            
            # norm_mode = ((prefix_mod - mod)+p)%p

            norm_mode = (prefix_mod-mod+p)%p
            
            if norm_mode in mod_dict:
                result = min(result, i-mod_dict[norm_mode])
            
            mod_dict[prefix_mod] = i
        
        return result if result != len(nums) else -1












