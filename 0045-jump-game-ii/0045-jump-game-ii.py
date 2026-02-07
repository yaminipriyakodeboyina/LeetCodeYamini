class Solution:
    def jump(self, nums: List[int]) -> int:
        mem = [(-1, float("inf"))]*(len(nums))
        mem[-1] = (1,0)
        def canJumpPosition(position):
            if mem[position][0] != -1:
                return mem[position]
            
            farthestPosition = min(position+nums[position], len(nums)-1)
            for i in range(position+1,farthestPosition+1):
                (x,y) = canJumpPosition(i)
                if x == 1:
                    mem[position] = (1, min(y+1,mem[position][1]))
            if mem[position][0] == -1:
                mem[position]=(0, float("inf"))
            return mem[position]
        result = canJumpPosition(0)
        return result[1]


        