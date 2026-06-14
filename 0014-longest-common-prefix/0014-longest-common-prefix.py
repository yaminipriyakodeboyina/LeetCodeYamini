class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        for col in range(len(strs[0])):

            for row in range(1, len(strs)):
                if len(strs[row]) == col or strs[row][col] != strs[0][col]:
                    return strs[0][:col]
        return strs[0]