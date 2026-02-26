class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if len(nums) <= 1:
            return nums
        n =  len(nums)
        start = count =0
        while count < n:
            current, prev = start, nums[start]
            while True:
                newIndex = (current+k) % n
                nums[newIndex], prev = prev, nums[newIndex]
                count += 1
                current = newIndex
                if start == current:
                    break
            start = start+1
        