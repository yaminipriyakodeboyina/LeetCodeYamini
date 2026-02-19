class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        total_travel = 0
        start = 0
        curr_travel=0
        for i in range(len(gas)):
            total_travel += gas[i]-cost[i] 
            curr_travel += gas[i]-cost[i]  
            if curr_travel < 0:  
                start = i+1
                curr_travel =0

        return start if total_travel>=0 else -1

