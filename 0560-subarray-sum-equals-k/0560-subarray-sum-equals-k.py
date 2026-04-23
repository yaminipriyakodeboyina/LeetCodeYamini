class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        '''
        sliding window
        1,1,1
        1,2,3
        1, -30, 1

        1,1,1.  1
        1, 2, 3

        0-1, 2-1. 3-1
        map = dict()
        total = 0
        for i in range(len(nums)):
            total += nums[1]
            if total -k in map:
                count += map[total=k]
            
            map[total] = map.get(total,0) + 1 

        return count
        
        '''
        # 1,1,1
        map = dict() # {}
        map[0] = 1
        count = 0 # 0
        total = 0 # 0
        for i in range(len(nums)): # 2
            total += nums[i]  #3
            if total-k in map: # 
                count += map[total-k] # 2
            
            map[total] = map.get(total,0) + 1   # (0-1), 1-1, 2-1

        return count