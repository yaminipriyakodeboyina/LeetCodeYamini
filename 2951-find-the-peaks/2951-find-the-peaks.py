class Solution:
    def findPeaks(self, mountain: List[int]) -> List[int]:
        result = []

        for i in range(len(mountain)):
            if i-1>= 0 and i+1 <= len(mountain)-1 and  mountain[i-1] < mountain[i] > mountain[i+1]:
                result.append(i)
        return result
        