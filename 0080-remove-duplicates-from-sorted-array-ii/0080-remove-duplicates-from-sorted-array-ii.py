class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        track = -1
        curr = 0
        count = 0

        while curr < len(nums):
            if nums[curr] == nums[track]:
                count += 1
            else:
                count =1
            nums[track+1] = nums[curr]
            if count <=2:
                track+=1
            curr+=1

        return track+1

# count, track, curr - 1,0,1
# count, track, curr - 2,1,2
# count, track, curr - 1,2,3
# count, track, curr - 2,3,4
# count, track, curr - 3,3,5
# count, track, curr - 1,4,6
# count, track, curr - 1,5,7
# count, track, curr - 2,6,8





        