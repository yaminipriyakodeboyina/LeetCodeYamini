class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:

        rows = len(strs)
        cols = len(strs[0])
        deleted_cols = set()
        for row in range(rows-1):
            for col in range(cols):
                if ord(strs[row][col]) > ord(strs[row+1][col]):
                    if col not in deleted_cols:
                        deleted_cols.add(col)
                        if len(deleted_cols) == cols:
                            return cols
        return len(deleted_cols)

        #TC O(r*c) SC O(c)
                







        # l = len(strs)
        # s = 0
        # for j in range(len(strs[0])):
        #     for i in range(0, l-1):
        #         # print(strs[i-1][j])
        #         if not strs[i][j] <= strs[i+1][j]:
        #             s += 1
        #             break
        # return s
