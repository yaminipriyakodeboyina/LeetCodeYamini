class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:

        result = [None]* len(score)


        heap = []

        for i in range(len(score)):
            heapq.heappush(heap, (-score[i], i)) # ((-5,0), (-4,1)(-3, 2), (-2, 3)(-1, 4))
        count = 0
        while heap:
            count += 1
            x,y = heapq.heappop(heap)
            if count == 1:
                result[y] = "Gold Medal"
            elif count == 2:
                result[y] = "Silver Medal"
            elif count == 3:
                result[y] = "Bronze Medal"
            else:
                result[y] = str(count)

        return result