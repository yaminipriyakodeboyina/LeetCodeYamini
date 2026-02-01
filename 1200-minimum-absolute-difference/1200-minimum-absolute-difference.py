class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        sortedArray = sorted(arr)
        result = []
        minAbsDiff = float("inf")
        for i in range(1, len(sortedArray)):
            diff = sortedArray[i] - sortedArray[i-1]
            if minAbsDiff > diff:
                result = [(sortedArray[i-1], sortedArray[i])]
                minAbsDiff = diff
            elif minAbsDiff == diff:
                result.append((sortedArray[i-1], sortedArray[i]))
        return result

            
