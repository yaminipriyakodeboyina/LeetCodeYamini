class Solution:
    def canJump(self, nums: List[int]) -> bool:
        def canJumpFromPosition(position):
            if mem[position] != -1:
                return mem[position] == 1
            
            farthestPosition = min(position+nums[position], len(nums)-1)
            for j in range(position+1, farthestPosition+1):
                if canJumpFromPosition(j):
                    mem[position] = 1
                    return True
            mem[position] = 0
            return False


        mem = [-1]* len(nums)
        mem[-1] =1
        return canJumpFromPosition(0)