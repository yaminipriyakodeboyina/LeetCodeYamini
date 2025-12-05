class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        
        
        def backtrack(nums, target, start):
            if len(nums) ==  k and target == n:
                if nums not in ans:
                    ans.append(nums)
                return
            if len(nums) >  k or target > n:
                return
            
            # start = cur_nums[-1] + 1 if cur_nums else 1
            for i in range(start,10):
                if i not in nums and target + i <= n and len(nums) < k:
                    nums.append(i)
                    backtrack(nums[:], target+i, i+1)
                    nums.pop()
                    
        ans =[]
        backtrack([],0,1)
        return ans
                    