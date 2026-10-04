class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        
        '''

        cost. += nums[i]

        total_gas += nums[i]


      '''
      

        '''
        gas[i] - amount of gas at ist station
        cost[i] - gas needed from i to i+1

        gas[i] - cost[i] > 0 and continues till the end

        iet
        '''
        n = len(gas)
        total_gain = 0
        curr_gain = 0
        start = 0
        for i in range(n):
            total_gain += gas[i] - cost[i]
            curr_gain += gas[i] - cost[i]
            if curr_gain < 0:
                start = i+1
                curr_gain = 0

        return start if total_gain >=0 else -1