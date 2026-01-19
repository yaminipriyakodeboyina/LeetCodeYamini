class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        h = []
        for num in nums:
            if num not in h:
                if len(h) >= 3 and num < h[0]:
                    continue
                heapq.heappush(h, num)
                heapq.heapify(h)
                if len(h) > 3:
                    heapq.heappop(h)
        return h[0] if len(h) == 3 else h[-1]

# s = Solution()
# print(s.thirdMax([3,2,1]))
        