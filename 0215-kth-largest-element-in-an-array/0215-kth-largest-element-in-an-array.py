class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # for i in range(k):
        #     l=max(nums)
        #     nums.remove(l)
        # return l
        # heapq.heapify(nums)
        return heapq.nlargest(k,nums)[-1]