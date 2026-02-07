class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # mem = [-1]* len(nums)
        # mem[-1] =1
        # def canJumpFromPosition(position):
        #     if mem[position] != -1:
        #         return mem[position] == 1
            
        #     farthestPosition = min(position+nums[position], len(nums)-1)
        #     for j in range(position+1, farthestPosition+1):
        #         if canJumpFromPosition(j):
        #             mem[position] = 1
        #             return True
        #     mem[position] = 0
        #     return False

        lastposition = len(nums)-1

        for i in range(len(nums)-1,-1,-1):
            if i + nums[i] >= lastposition:
                lastposition = i
        return lastposition == 0




        
        # return canJumpFromPosition(0)