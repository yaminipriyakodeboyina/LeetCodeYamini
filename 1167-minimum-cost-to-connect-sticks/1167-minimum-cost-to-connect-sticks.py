class Solution:
    def connectSticks(self, sticks: List[int]) -> int:
        heapq.heapify(sticks)
        ans = 0
        while len(sticks) > 1:
            stick1 = heapq.heappop(sticks)
            stick2 = heapq.heappop(sticks)
            newstick = stick1 + stick2
            ans += newstick
            heapq.heappush(sticks, newstick)
        return ans
            