class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        l = len(strs)
        s = 0
        for j in range(len(strs[0])):
            for i in range(0, l-1):
                # print(strs[i-1][j])
                if not strs[i][j] <= strs[i+1][j]:
                    s += 1
                    break
        return s
