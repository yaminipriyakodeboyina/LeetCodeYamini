class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:


        '''
        set
        iterate over the nums:
            if num is in set
                return True
        return False
        '''

        nums_so_far = set()

        for num in nums:
            if num in nums_so_far:
                return True
            nums_so_far.add(num)
        return False












        # seen = set()
        # for n in nums:
        #     if n in seen:
        #         return True
        #     seen.add(n)
        # return False