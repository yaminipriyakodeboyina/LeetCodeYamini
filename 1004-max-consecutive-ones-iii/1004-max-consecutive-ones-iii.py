class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:

        '''
        used = 0
        iterate over nums
        expand the k till I filped k zeros
        if we encounter another 0 while used ==k
        increament start till used < k
        increase the used +1 with new zeror
        cal max_length

        tc O(n) sc O(1)
        aff
        expand the window
        if nums[i] is zero :
            if used == k:
            while used <k:
                start += 1

            used +=1
        cal max_length

        '''

        zeros_flipped = 0
        left = 0
        result = 0

        for i in range(len(nums)):
            
            if nums[i] == 0:

                zeros_flipped += 1

                while zeros_flipped > k:

                    if nums[left] == 0:
                        zeros_flipped -=1
                    left += 1

            result = max(result, i-left+1)
        
        return result
                


        