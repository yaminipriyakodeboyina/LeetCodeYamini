class Solution:
    def repeatedNTimes(self, nums: List[int]) -> int:
        s = sum(nums)
        seen = set()
        xSum =0
        for n in nums:
            if n not in seen:
                xSum = xSum + n
                seen.add(n)
        print(s)
        print(xSum)
        l = len(nums)//2
        return (s -xSum)//(l-1)