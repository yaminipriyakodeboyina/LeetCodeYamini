class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        counts = collections.Counter(nums)
        print(counts)
        print(max(counts.keys(), key=counts.get))
        return max(counts.keys(), key=counts.get)
        