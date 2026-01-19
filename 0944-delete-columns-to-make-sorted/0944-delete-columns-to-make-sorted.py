class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        s = set()
        l = len(strs)
        for i in range(0, l-1):
            # print(i)
            for j in range(len(strs[0])):
                print(j)
                # print(strs[i-1][j])
                if not strs[i][j] <= strs[i+1][j]:
                    s.add(j)
                    continue
        return len(s)
