class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:

        prefix = [0]

        for number in nums:
            prefix.append(prefix[-1]+number)

        candidates = deque()
        result = len(nums) + 1
        for i, current in enumerate(prefix):

            while candidates and current - prefix[candidates[0]] >= k:
                result = min(result, i - candidates.popleft())

            while candidates and prefix[candidates[-1]] >= current:
                candidates.pop()

            candidates.append(i)
        return result if result != len(nums)+1 else -1
            




        