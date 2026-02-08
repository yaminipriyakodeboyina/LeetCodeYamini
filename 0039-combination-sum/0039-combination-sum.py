class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        def getCombination(combination, pointer):
            s = sum(combination)
            if s == target:
                result.append(combination)
                return
            elif s > target:
                return 

            for i in range(pointer,len(candidates)):
                if candidates[i] <= target - s:
                    getCombination(combination.copy()+[candidates[i]], i)
            return
        getCombination([], 0)
        return result
                

                