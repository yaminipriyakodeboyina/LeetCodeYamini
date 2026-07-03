class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        '''
        6,2,3,4,5,1
        2,4,6,1,2,3
        lets have p0, curr,p2
        '''

        curr = 0
        p2 = len(nums)-1

        while p2 >= curr:
            if nums[curr] % 2 == 0:
                curr+=1
            else:
                nums[curr], nums[p2] = nums[p2],nums[curr]
                p2-=1
        return nums
        