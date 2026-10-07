class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:

        '''
        iterate through the numbers
            calculate the presum
            let x = presum modulo k
            check k - x in dict
                if yest result += count
            increament x  in dict by 1
        return result

        O(n)
        O(n)
        [] - return 0
        [1,2,3]
        3
        '''
        presum = 0
        result = 0
        remainder = defaultdict(int)
        remainder[0] += 1
        for i in range(len(nums)):
            presum += nums[i]
            x = presum % k
            x = (x+k) % k

            result += remainder[x]
            remainder[x] += 1
        return result

        '''
        [2,3,8]
        k= 3

        i      presum    x     k-x     remainder                result
        0       1        1      2        0 -3, 1- 1               3     
        1       3        0              
        2       6        0.  


        result = 3            
        
        '''




















        # '''

        # 3,4,5,6,7,8

        # index       prefix     Need         dict        result
        #                                     0-3
        # 0           3%2 = 1     2-1=1       1-2
        # 1           1+4 = 1     2-1=1                       4   
        # 2           0           0
        # 3           0           0

        # dict 0:1
        # iterate over the nums:
        #     cal prefix sum and do % k to get prefix
        #     check prefix[i] - k  or 0  in dict and add to count
        #     put dict[prefix[i]] +=1
        # return result
        # '''
        