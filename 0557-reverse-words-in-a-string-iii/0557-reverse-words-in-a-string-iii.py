class Solution:
    def reverseWords(self, s: str) -> str:


        def reverse(i,j):
            for k in range(j,i-1,-1):
                result.append(s[k])
            
        start = 0
        end = 0
        result = []
        while end < len(s):
            if s[end] == " ":
                reverse(start, end-1)
                result.append(s[end])
                start = end+1
            end += 1
        reverse(start,end-1)

        return "".join(result)


        # result = []

        # def reverse(i, j):
        #     for k in range(j, i - 1, -1):
        #         result.append(s[k])

        # start = 0

        # for end in range(len(s)):
        #     if s[end] == " ":
        #         reverse(start, end - 1)
        #         result.append(" ")
        #         start = end + 1

        # reverse(start, len(s) - 1)

        # return "".join(result)
        