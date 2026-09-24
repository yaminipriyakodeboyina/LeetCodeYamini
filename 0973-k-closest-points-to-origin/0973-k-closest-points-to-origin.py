class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:


        heap = []

        for x, y in points:
            dist = math.sqrt(x**2 + y**2)
            heapq.heappush(heap, (-dist, (x,y)))
            if len(heap) > k:
                heapq.heappop(heap)
        
        result = [point for _, point in heap]
        return result





        # heap = []
        # for point in points:
        #     x,y = point[0], point[1]
        #     dist = sqrt(x**2+y**2)
        #     heapq.heappush(heap, (-dist,point)) 
        #     if len(heap) > k:
        #         heapq.heappop(heap)

        # return [item[1] for item in heap]