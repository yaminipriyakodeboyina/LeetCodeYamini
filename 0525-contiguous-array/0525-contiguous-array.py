class Solution:
    def findMaxLength(self, nums: List[int]) -> int:

        '''
        presum

        o -> -1

        sum 0

        iterate over the numbers and change 0 to -1

        dict with 0 - 1
        iterate over the numbers
            cal presum
            check if presum in the dict
                if yes, calculate the distance and keep max

                if no, then add the index to dict with prefic as key

                presum - presum_prev = 0

        0, 1, 2
            -1 1          
        '''
        if len(nums) == 0:
            return 0

        for i in range(len(nums)):
            if nums[i] == 0:
                nums[i] = -1

        presum = 0
        presum_index = {}
        presum_index[0] = -1
        result = 0
        for i in range(len(nums)):

            presum += nums[i]

            if presum in presum_index:
                result = max(result, i-presum_index[presum])
            else:
                presum_index[presum] = i
        return result


        '''
        1, 0, 1, 1, 0

        1, -1, 1, 1, -1

        i      presum       result      prefix_index
                              0             0- -1
        0       1                           1- 0
        1       0              2
        2       1             2     
        3       2                           2- 3
        4       1             4                

        result 4
        '''















        # '''

        # 1,0,1,1,01

        # 1,-1,1,1-1,-1

        # dict    index       presum    Premum-k     max_lenth
        # 0-(-1)      0          1          1              0
        # 1-0         1          0          0              2
        # 2-3         2          1          1             2
        #             3          2          2            2
        #             4          1                        3   
        #             5          0     








        # binary - 1 0

        # count 0 and count 1

        # 0,1,0
        # -1,1,-1
        # -1,0,-1

        # -1-(-1)=0

        # tahe 0 as -1
        # find max sunbarray that sum = 0
        
        # prefix + hashmap

        # iterate through nums array
        # we check prefix - nums[1] in dict
        #     cal i-dict[val] get max of max_so_far andi -dict[val]
        # we cal the prefix and store in dict dict[prefix] if prefix not in dict
        # return result

        # 1,1,1,0,0,0,1,0,1
        # 0,1,2,3,4,5,6,7,8
        # i = 8
        # prefix = 1
        # max_so_far = 8 # max(0, 5+1)
        # 0 -> -1
        # 1 -> 0
        # 2 -> 1
        # 3 -> 2
        

        # '''

        # prefix_dict = {}

        # prefix_dict[0]=-1
        # prefix = 0
        # max_so_far = 0

        # for i in range(len(nums)):
        #     if nums[i]==1:
        #         prefix = prefix+nums[i] # prefix-0= u
        #     else:
        #         prefix = prefix-1
        #     if prefix in prefix_dict:
        #         max_so_far = max(max_so_far, i-prefix_dict[prefix])
        #     else:
        #         prefix_dict[prefix] = i
        # return max_so_far
        