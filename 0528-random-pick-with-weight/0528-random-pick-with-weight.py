class Solution:

    def __init__(self, w: List[int]):
        self.prefixSums = []
        
        prefixSum = 0
        for i in range(len(w)):
            prefixSum += w[i]
            self.prefixSums.append(prefixSum)
        self.total = prefixSum

    def pickIndex(self) -> int:
        target = random.randint(1, self.total)
        left = 0
        right = len(self.prefixSums)-1
        while left < right:
            mid = (left +right)//2
            if self.prefixSums[mid] < target:
                left = mid + 1
            else:
                right = mid
        return left





# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()