class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows <= 1:
            return s
        resultList = [[] for _ in range(numRows)]
        direction = 1
        curr=0
        i =0
        while i< len(s):
            resultList[curr].append(s[i])
            if curr == len(resultList) -1:
                direction = -1
            elif curr == 0:
                direction = 1
            curr = curr +direction
            i += 1
        result = ""
        for i in range(len(resultList)):
            result = result + "".join(resultList[i])
        return result


