class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        seen = set()
        for i in range(len(nums)):
            if nums[i] in seen:
                return True
            seen.add(nums[i])
            if len(seen) > k:
                seen.remove(nums[i-k])
        return False
        # d = {}
        # for i in range(len(nums)):
        #     if nums[i] in d:
        #         print(d.get(100, []))
        #         for v in d[nums[i]]:
        #             if i - v <= k:
        #                 return True
        #     else:
        #         d[nums[i]] = []
        #     d[nums[i]].append(i)
        # return False
