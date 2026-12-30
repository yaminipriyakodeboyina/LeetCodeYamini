class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        '''
        nums

        target

        indices add up to the target

        one solution 
        return [i,j]

        brute force
        O(n^2)

        hash set
        nums -> indices
        iterate over the numbers:
            complement  = target - nums[i]
            if complement is in hash set
                return indeces
            save nums[i] -> i in hash set

        return None

        time complexity O(n)
        space complexity O(n)

        '''

        n = len(nums)
        store = {}

        for i in range(n):    
            complement = target - nums[i]
            if complement in store:
                return [i, store[complement]]
            store[nums[i]] = i
        
        return None


        