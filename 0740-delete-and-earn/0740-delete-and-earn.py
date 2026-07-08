class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        
        
        '''

        1,2,3,4,5
        
        2

        1,2,3


        '''

        count = Counter(nums)

        max_num = max(nums)
        points = [0] * (max_num + 1)

        for num, freq in count.items():
            points[num] = num * freq

        prev2 = 0
        prev1 = 0

        for x in range(max_num + 1):
            curr = max(prev1, prev2 + points[x])
            prev2 = prev1
            prev1 = curr

        return prev1

