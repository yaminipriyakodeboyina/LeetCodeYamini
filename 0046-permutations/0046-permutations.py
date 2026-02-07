class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        def getPermutations(permutation):
            if len(permutation) == len(nums):
                result.append(permutation)
                return
                
            for num in nums:
                if num not in permutation:
                    getPermutations(permutation.copy() + [num])
            return
        
        getPermutations([])
        return result

