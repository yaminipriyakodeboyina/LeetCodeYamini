class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        l = len(strs)
        s = set()
        for i in range(0, l-1):
            # print(i)
            for j in range(len(strs[0])):
                if j not in s:
                    # print(strs[i-1][j])
                    if not strs[i][j] <= strs[i+1][j]:
                        s.add(j)
                        continue
        return len(s)
