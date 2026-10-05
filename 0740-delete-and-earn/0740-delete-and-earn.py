from collections import Counter
class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:


        '''
        2   5   3   4   7   8   2
        0   1   2   3   4   5


        counter

        last_prev = 0
        prev = 0

        iterate over the values till the max value
            curr = max(last_prev+ferq[i], prev)
            last_prev = prev
            prebv = curr

        '''

        count = Counter(nums)

        max_num =  max(count.keys())

        points = [0]*(max_num+1)
        for num, freq in count.items():
            points[num] = num*freq

        last_prev = 0
        prev = 0
        for i in range(max_num+1):
            temp= max(last_prev+points[i], prev)
            last_prev = prev
            prev = temp
        return prev
            



        
        
        # '''

        # 1,2,3,4,5
        
        # 2

        # 1,2,3


        # 5,4,2,3,3,2

        # '''

        # count = Counter(nums)

        # max_num = max(nums)
        # points = [0] * (max_num + 1)

        # for num, freq in count.items():
        #     points[num] = num * freq

        # prev2 = 0
        # prev1 = 0

        # for x in range(max_num + 1):
        #     curr = max(prev1, prev2 + points[x])
        #     prev2 = prev1
        #     prev1 = curr

        # return prev1

