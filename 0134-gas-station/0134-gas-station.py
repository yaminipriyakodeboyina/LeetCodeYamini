class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        
        '''

        cost. += nums[i]

        total_gas += nums[i]


        '''
        n = len(gas)
        total_gas = 0
        start = 0
        curr_gain = 0
        for i in range(n):
            total_gas += gas[i]-cost[i]
            curr_gain += gas[i] - cost[i]
            if curr_gain < 0:
                curr_gain = 0
                start = i+1
        return start if total_gas >= 0 else -1
        